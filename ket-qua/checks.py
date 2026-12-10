"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Add at least three rule_* functions. Each returns a list of error codes.

# Quy ước bắt buộc:
# - Tên hàm bắt đầu bằng `rule_`.
# - Giao diện: `def rule_ten(box, ctx):`
# - Trả về list mã lỗi, ví dụ `["E6"]`, `["E1"]` hoặc `[]`.
# - Không tự đọc CSV hay BIN trong từng rule; sử dụng dữ liệu qua `box` và `ctx`.
# - Không sửa `load_snapshot`, `load_points`, `Context` hoặc `main`.
# - Các luật chỉ gắn cờ để kiểm tra lại, không tự động sửa cuboid.

# Gửi lại phần code và giải thích ngưỡng sử dụng để mình tích hợp vào `ket-qua/checks.py`.

def _box_corners(box):
    """Return the four BEV corners of an oriented cuboid."""
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    local = [
        (box["l"] / 2, box["w"] / 2),
        (box["l"] / 2, -box["w"] / 2),
        (-box["l"] / 2, -box["w"] / 2),
        (-box["l"] / 2, box["w"] / 2),
    ]
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in local
    ]


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _polygon_area(poly):
    if len(poly) < 3:
        return 0.0
    total = 0.0
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        total += p[0] * q[1] - q[0] * p[1]
    return abs(total) * 0.5


def _polygon_intersection(subject, clip):
    """Sutherland-Hodgman clipping for two convex polygons."""
    output = list(subject)

    signed_area = sum(
        _cross(clip[i], clip[(i + 1) % len(clip)])
        for i in range(len(clip))
    )
    orientation = 1.0 if signed_area >= 0 else -1.0

    for i, a in enumerate(clip):
        b = clip[(i + 1) % len(clip)]
        edge = (b[0] - a[0], b[1] - a[1])
        source = output
        output = []

        if not source:
            break

        def inside(p):
            rel = (p[0] - a[0], p[1] - a[1])
            return orientation * _cross(edge, rel) >= -1e-9

        def intersection(p, q):
            direction = (q[0] - p[0], q[1] - p[1])
            rel = (p[0] - a[0], p[1] - a[1])
            denominator = _cross(edge, direction)

            if abs(denominator) < 1e-12:
                return q

            t = -_cross(edge, rel) / denominator
            return (
                p[0] + t * direction[0],
                p[1] + t * direction[1],
            )

        previous = source[-1]
        for current in source:
            if inside(current):
                if not inside(previous):
                    output.append(intersection(previous, current))
                output.append(current)
            elif inside(previous):
                output.append(intersection(previous, current))
            previous = current

    return output


def _bev_iou(box_a, box_b):
    """Calculate BEV IoU between two oriented cuboids."""
    poly_a = _box_corners(box_a)
    poly_b = _box_corners(box_b)

    area_a = box_a["l"] * box_a["w"]
    area_b = box_b["l"] * box_b["w"]

    intersection = _polygon_intersection(poly_a, poly_b)
    intersection_area = _polygon_area(intersection)

    union = area_a + area_b - intersection_area
    return intersection_area / union if union > 0 else 0.0


def rule_overlap(box, ctx):
    """Flag overlapping cuboids (BEV-IoU > 0.30) on both boxes in the pair."""
    for other in ctx.neighbors(box, 8.0):
        if other["id"] == box["id"]:
            continue
        if _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ego(box, ctx):
    """Flag ghost detections located inside the ego-vehicle footprint."""
    dist = math.hypot(box["x"], box["y"])
    return ["E6"] if dist < 1.6 and abs(box["x"]) < 0.45 else []


def rule_class_dim(box, ctx):
    """Flag Car labels whose physical dimensions match Truck or Bus per R-XBT-05."""
    if box["cls"] == "Car" and (box["l"] > 6.5 or (box["w"] > 2.35 and box["h"] > 2.40)):
        return ["E4"]
    return []


def rule_center(box, ctx):
    """Flag severe center offset where LiDAR points cluster tightly at a box edge.

    Because LiDAR sees only the near face of large vehicles, we compare median
    local coordinates (u, v) relative to box dimensions so normal one-sided
    vehicle returns are not over-flagged.
    """
    points = ctx.points_in_box(box)
    if len(points) < 15:
        return []

    dx = points[:, 0] - box["x"]
    dy = points[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = c * dx + s * dy
    v = -s * dx + c * dy
    med_u = abs(float(np.median(u)))
    med_v = abs(float(np.median(v)))
    offset = math.hypot(med_u, med_v)

    if box["cls"] in {"Pedestrian", "Cyclist"}:
        return ["E7"] if offset > 0.55 and (med_u > 0.42 * box["l"] or med_v > 0.42 * box["w"]) else []
    return ["E7"] if offset > 1.85 and (med_u > 0.45 * box["l"] or med_v > 0.45 * box["w"]) else []


def rule_axis(box, ctx):
    """Flag a possible mismatch between box heading axis and LiDAR PCA axis.

    Requires sufficient longitudinal span (u_span >= 1.2 m) and strong elongation
    (major/minor >= 3.0) so flat front/rear bumpers viewed head-on are not flagged.
    """
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []

    points = ctx.points_in_box(box)
    if len(points) < 20:
        return []

    dx = points[:, 0] - box["x"]
    dy = points[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = c * dx + s * dy
    if float(np.percentile(u, 98) - np.percentile(u, 2)) < 1.2:
        return []

    xy = points[:, :2]
    centered = xy - np.mean(xy, axis=0)
    covariance = np.cov(centered, rowvar=False)
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)

    minor = max(float(eigenvalues[0]), 1e-9)
    major = float(eigenvalues[1])
    if major / minor < 3.0:
        return []

    principal = eigenvectors[:, 1]
    point_yaw = math.atan2(principal[1], principal[0])
    delta = abs((point_yaw - box["yaw"] + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if delta > math.radians(35) else []



def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
