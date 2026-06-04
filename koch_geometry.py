"""二阶科赫曲线生成器 — 5 个独立缩进角度控制

Second-Order Koch Curve Generator with 5 independent indentation angles.

与传统固定 60° 的科赫曲线不同，本模块允许分别控制每一层、每一段的
缩进角度（apex angle），产生丰富多样的分形曲线形状。

Usage:
    from koch_geometry import koch_curve_2nd_order

    # 标准 Koch（全 60°）
    pts = koch_curve_2nd_order(length=30, theta0=60, theta1=60,
                                theta2=60, theta3=60, theta4=60)

    # 不对称探索
    pts = koch_curve_2nd_order(length=30, theta0=80, theta1=40,
                                theta2=70, theta3=30, theta4=60)
"""

import math
from typing import Optional, Sequence, Tuple

# ── Pure-Python fallback (no numpy required) ──────────────────────
# All functions work with either numpy arrays or plain lists/tuples.
# When numpy is available, numpy arrays are returned for performance.
try:
    import numpy as np
    _HAS_NUMPY = True
except ImportError:
    np = None  # type: ignore
    _HAS_NUMPY = False


def _array(arr, dtype=float):
    """Convert to numpy array if available, else return as list."""
    if _HAS_NUMPY:
        return np.array(arr, dtype=dtype)
    return list(arr)


def _norm(vec) -> float:
    """Vector norm."""
    if _HAS_NUMPY:
        return float(np.linalg.norm(vec))
    return math.sqrt(sum(v * v for v in vec))


def koch_segment(p_start, p_end, theta_deg: float = 60.0, scale_factor: float = 1.0):
    """Apply one Koch iteration to a single line segment.

    Replaces segment P_start→P_end with 4 sub-segments forming a triangle
    bump in the middle.

    Args:
        p_start: Start point (x, y) or (x, y, z).
        p_end: End point (x, y) or (x, y, z).
        theta_deg: Apex angle of the isosceles triangle (degrees).
                   Standard Koch = 60°. θ→0° = tall spike, θ→180° = flat.
        scale_factor: Multiplier on indentation height (1.0 = standard).

    Returns:
        List of 5 points: [start, P1, C, P2, end] defining 4 sub-segments.
    """
    dim = len(p_start)
    vec = [p_end[i] - p_start[i] for i in range(dim)]
    length = _norm(vec)

    if length < 1e-12:
        return [p_start[:] for _ in range(5)]

    # Unit direction along segment
    u = [v / length for v in vec]

    # Unit normal (90° CCW)
    if dim == 2:
        n = [-u[1], u[0]]
    else:
        n = [-u[1], u[0], 0.0]
        n_norm = _norm(n)
        if n_norm < 1e-12:
            n = [1.0, 0.0, 0.0]
        else:
            n = [v / n_norm for v in n]

    # Third-points
    p1 = [p_start[i] + vec[i] / 3.0 for i in range(dim)]
    p2 = [p_start[i] + 2.0 * vec[i] / 3.0 for i in range(dim)]

    # Apex height: h = (L/6) * cot(θ/2)
    theta_rad = math.radians(theta_deg)
    height = (length / 6.0) / math.tan(theta_rad / 2.0) * scale_factor

    midpoint = [(p1[i] + p2[i]) / 2.0 for i in range(dim)]
    c = [midpoint[i] + n[i] * height for i in range(dim)]

    return [p_start, p1, c, p2, p_end]


def koch_curve_2nd_order(
    length: float = 30.0,
    theta0: float = 60.0,
    theta1: float = 60.0,
    theta2: float = 60.0,
    theta3: float = 60.0,
    theta4: float = 60.0,
    direction: Optional[Sequence[float]] = None,
    start_point: Optional[Sequence[float]] = None,
) -> "list | np.ndarray":
    """Generate a 2nd-order Koch curve with 5 independent indentation angles.

    **Angle mapping** (left to right along the curve):

    ```
    Order 0:  A ═══════════════════════════════════ B   (base segment)

    Order 1:  A ─── P₁ ─── C ─── P₂ ─── B
                   θ₀ controls C's height

    Order 2:  Each of the 4 segments gets its own θ:
              θ₁: A→P₁   (left arm)        [蓝 Blue]
              θ₂: P₁→C   (left tri side)   [绿 Green]
              θ₃: C→P₂   (right tri side)  [橙 Orange]
              θ₄: P₂→B   (right arm)       [红 Red]
    ```

    Args:
        length: Total end-to-end length of base segment.
        theta0: Order-1 indentation angle (degrees). Controls the big
                middle triangle. Standard Koch = 60°.
        theta1: Order-2 angle for left arm segment A→P₁.
        theta2: Order-2 angle for left triangle side P₁→C.
        theta3: Order-2 angle for right triangle side C→P₂.
        theta4: Order-2 angle for right arm segment P₂→B.
        direction: Direction vector of base segment (auto-normalized).
                   Default: +X axis.
        start_point: Starting point. Default: origin.

    Returns:
        Array of (17, D) vertices. 17 points = 16 segments = 4².
        Type is numpy.ndarray if numpy is available, else plain list.

    Example:
        >>> from koch_geometry import koch_curve_2nd_order
        >>> pts = koch_curve_2nd_order(30, 60, 60, 60, 60, 60)
        >>> len(pts)
        17
        >>> # Extreme asymmetry
        >>> pts = koch_curve_2nd_order(30, 80, 40, 70, 30, 60)
    """
    if direction is None:
        direction = [1.0, 0.0, 0.0]
    direction = list(direction)
    d_norm = _norm(direction)
    direction = [v / d_norm for v in direction]

    if start_point is None:
        start_point = [0.0] * len(direction)
    start_point = list(start_point)

    A = start_point
    B = [A[i] + direction[i] * length for i in range(len(direction))]

    # ── Order 1 ──
    o1 = koch_segment(A, B, theta_deg=theta0)
    # o1 = [A, P1, C, P2, B]

    # ── Order 2: each segment gets its own theta ──
    segs = [
        koch_segment(o1[0], o1[1], theta_deg=theta1),  # A → P1
        koch_segment(o1[1], o1[2], theta_deg=theta2),  # P1 → C
        koch_segment(o1[2], o1[3], theta_deg=theta3),  # C → P2
        koch_segment(o1[3], o1[4], theta_deg=theta4),  # P2 → B
    ]

    # Merge, skipping duplicate start of each sub-segment
    if _HAS_NUMPY:
        vertices = np.array(segs[0])
        for s in range(1, 4):
            vertices = np.vstack([vertices, np.array(segs[s][1:])])
    else:
        vertices = list(segs[0])
        for s in range(1, 4):
            vertices.extend(segs[s][1:])

    return vertices


def koch_curve_2nd_order_2d(
    length: float = 30.0,
    theta0: float = 60.0,
    theta1: float = 60.0,
    theta2: float = 60.0,
    theta3: float = 60.0,
    theta4: float = 60.0,
) -> "list | np.ndarray":
    """2D convenience wrapper. Returns (17, 2) points in XY plane."""
    pts = koch_curve_2nd_order(
        length=length,
        theta0=theta0, theta1=theta1, theta2=theta2,
        theta3=theta3, theta4=theta4,
        direction=[1.0, 0.0, 0.0],
        start_point=[0.0, 0.0, 0.0],
    )
    if _HAS_NUMPY:
        return pts[:, :2]
    return [[p[0], p[1]] for p in pts]


def segment_length_ratio(theta_deg: float) -> float:
    """Length multiplier for one Koch iteration.

    A segment of length L becomes 4 segments with total length:
        L * (2 + 4·sin(θ/2)) / 3

    For θ=60°: (2 + 4×0.5)/3 = 4/3 (standard Koch).
    """
    s = math.sin(math.radians(theta_deg) / 2.0)
    return (2.0 + 4.0 * s) / 3.0


def total_curve_length(
    base_length: float,
    theta0: float = 60.0,
    theta1: float = 60.0,
    theta2: float = 60.0,
    theta3: float = 60.0,
    theta4: float = 60.0,
) -> float:
    """Compute total curve length analytically.

    Returns the absolute length (not ratio) after 2 Koch iterations.
    """
    r0 = segment_length_ratio(theta0)
    total = base_length * r0

    s0 = math.sin(math.radians(theta0) / 2.0)
    arm_len = base_length / 3.0
    side_len = base_length * s0 * 2.0 / 3.0

    for seg_len, theta in [
        (arm_len, theta1),
        (side_len, theta2),
        (side_len, theta3),
        (arm_len, theta4),
    ]:
        total += seg_len * (segment_length_ratio(theta) - 1.0)

    return total


def get_order1_points(
    length: float = 30.0,
    theta0: float = 60.0,
) -> "list | np.ndarray":
    """Get the 5 order-1 vertices (useful for understanding the skeleton).

    Returns [A, P1, C, P2, B] where C is the middle triangle apex.
    """
    A = [0.0, 0.0, 0.0]
    B = [length, 0.0, 0.0]
    return koch_segment(A, B, theta_deg=theta0)


# ── Demo ────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("二阶科赫曲线生成器 — 5角度演示")
    print("=" * 55)

    configs = [
        ("标准 Koch (全 60°)", 60, 60, 60, 60, 60),
        ("不对称探索", 80, 40, 70, 30, 60),
        ("尖峰三角", 40, 80, 80, 80, 80),
        ("极端混合", 30, 60, 10, 150, 60),
        ("全直角 (90°)", 90, 90, 90, 90, 90),
    ]

    for name, *thetas in configs:
        pts = koch_curve_2nd_order_2d(30, *thetas)
        tlen = total_curve_length(30, *thetas)
        ratio = tlen / 30
        print(f"\n{name}: θ={thetas}")
        print(f"  顶点数: {len(pts)}, 总长: {tlen:.2f}, 长度比: {ratio:.4f}")
        # Show first 3 and last point
        print(f"  起点: ({pts[0][0]:.1f}, {pts[0][1]:.1f})")
        print(f"  终点: ({pts[-1][0]:.1f}, {pts[-1][1]:.1f})")

    print("\n" + "=" * 55)
    print("运行成功！打开 index.html 进行交互式探索。")
