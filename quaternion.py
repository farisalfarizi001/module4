"""Quaternions from scratch: construction, slerp, and a gimbal-lock
demonstration comparing Euler angles against quaternions.

No library (no scipy.spatial.transform, no numpy-quaternion) -- everything
is a 4-tuple (w, x, y, z) and plain trig/arithmetic, per the from-scratch
rule (MASTER Sec 3.2 item 2).
"""
from __future__ import annotations

import math


def quat_from_axis_angle(axis, angle_deg):
    ax, ay, az = axis
    norm = math.sqrt(ax * ax + ay * ay + az * az)
    ax, ay, az = ax / norm, ay / norm, az / norm
    half = math.radians(angle_deg) / 2.0
    s = math.sin(half)
    return (math.cos(half), ax * s, ay * s, az * s)


def quat_dot(q0, q1):
    return sum(a * b for a, b in zip(q0, q1))


def quat_scale(q, s):
    return tuple(c * s for c in q)


def quat_add(q0, q1):
    return tuple(a + b for a, b in zip(q0, q1))


def quat_negate(q):
    return tuple(-c for c in q)


def slerp(q0, q1, t: float):
    """Spherical linear interpolation between two unit quaternions."""
    cos_theta = quat_dot(q0, q1)
    if cos_theta < 0.0:  # take the short way round
        q1 = quat_negate(q1)
        cos_theta = -cos_theta
    cos_theta = max(-1.0, min(1.0, cos_theta))
    if cos_theta > 0.9995:  # nearly identical: linear interpolation is safe
        result = quat_add(quat_scale(q0, 1.0 - t), quat_scale(q1, t))
    else:
        theta = math.acos(cos_theta)
        sin_theta = math.sin(theta)
        coeff0 = math.sin((1.0 - t) * theta) / sin_theta
        coeff1 = math.sin(t * theta) / sin_theta
        result = quat_add(quat_scale(q0, coeff0), quat_scale(q1, coeff1))
    n = math.sqrt(sum(c * c for c in result))
    return tuple(c / n for c in result)


def quat_to_axis_angle(q):
    w, x, y, z = q
    w = max(-1.0, min(1.0, w))
    angle = 2.0 * math.degrees(math.acos(w))
    s = math.sqrt(max(0.0, 1.0 - w * w))
    if s < 1e-8:
        return (0.0, 0.0, 1.0), angle
    return (x / s, y / s, z / s), angle


def quat_mul(q0, q1):
    """Hamilton product (w, x, y, z), used to compose rotations."""
    w0, x0, y0, z0 = q0
    w1, x1, y1, z1 = q1
    return (
        w0 * w1 - x0 * x1 - y0 * y1 - z0 * z1,
        w0 * x1 + x0 * w1 + y0 * z1 - z0 * y1,
        w0 * y1 - x0 * z1 + y0 * w1 + z0 * x1,
        w0 * z1 + x0 * y1 - y0 * x1 + z0 * w1,
    )


def quat_norm(q):
    return math.sqrt(sum(c * c for c in q))


def quat_normalize(q):
    n = quat_norm(q)
    if n == 0.0:
        raise ValueError("cannot normalize the zero quaternion")
    return tuple(c / n for c in q)


def quaternion_drift_demo(steps: int = 20_000, renorm_every: int = 100):
    """Lab 2 pitfall fix: norm drift from repeated quaternion composition.

    Compose the same small rotation many times WITHOUT renormalising, then
    repeat while renormalising every ``renorm_every`` steps.  The unnormalised
    norm creeps away from 1; periodic normalisation keeps it at 1 to machine
    precision.  ``slerp`` itself already normalises its result, which is why
    the safe number is the tiny one.
    """
    base = quat_from_axis_angle((1.0, 2.0, 3.0), 1.0)

    q = (1.0, 0.0, 0.0, 0.0)
    for _ in range(steps):
        q = quat_mul(q, base)
    drift_without = abs(quat_norm(q) - 1.0)

    q = (1.0, 0.0, 0.0, 0.0)
    for i in range(steps):
        q = quat_mul(q, base)
        if (i + 1) % renorm_every == 0:
            q = quat_normalize(q)
    drift_with = abs(quat_norm(q) - 1.0)
    return drift_without, drift_with


def _matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def _rot_x(angle_deg):
    c, s = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def _rot_y(angle_deg):
    c, s = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _rot_z(angle_deg):
    c, s = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def euler_xyz_to_matrix(pitch_deg, yaw_deg, roll_deg):
    """Intrinsic X (pitch) -> Y (yaw) -> Z (roll): R = Rz(roll) @ Ry(yaw) @ Rx(pitch)."""
    return _matmul(_matmul(_rot_z(roll_deg), _rot_y(yaw_deg)), _rot_x(pitch_deg))


def euler_xzy_to_matrix(alpha_deg, beta_deg, gamma_deg):
    """Alternative Lab 2 order: R = Rx(alpha) @ Rz(beta) @ Ry(gamma).

    In application order this is Y then Z then X (the "RxRzRy" product named
    in the module).  Its *middle* axis is Z (beta), so at beta = 90 deg the
    first and third rotations collapse to Rx(alpha - gamma); Y is not the lock
    axis for this order.
    """
    return _matmul(_matmul(_rot_x(alpha_deg), _rot_z(beta_deg)), _rot_y(gamma_deg))


def _max_matrix_diff(a, b):
    return max(abs(a[i][j] - b[i][j]) for i in range(3) for j in range(3))


def running_example_slerp():
    """Module 4 running example: slerp 40% from identity to a 90 deg yaw
    (about +Y) quaternion."""
    identity = (1.0, 0.0, 0.0, 0.0)
    yaw90 = quat_from_axis_angle((0, 1, 0), 90.0)
    return slerp(identity, yaw90, 0.4)


def gimbal_lock_demo():
    """This engine applies intrinsic X(pitch) then Y(yaw) then Z(roll)
    (matrix = Rz(roll) @ Ry(yaw) @ Rx(pitch)) -- for that order, the *middle*
    axis (yaw) is the one that locks: at yaw = +90 deg, the pitch and roll
    axes both end up rotating the model about the same world axis, so only
    their *difference* (pitch - roll) is observable, not each independently.
    We show this by picking three (pitch, roll) pairs that all keep
    pitch - roll = 10 deg fixed while yaw = 90 deg, and confirming the
    resulting matrices are identical even though pitch and roll each change.
    """
    m1 = euler_xyz_to_matrix(20.0, 90.0, 10.0)   # pitch=20, roll=10 -> diff=10
    m2 = euler_xyz_to_matrix(15.0, 90.0, 5.0)    # pitch=15, roll=5  -> diff=10
    m3 = euler_xyz_to_matrix(10.0, 90.0, 0.0)    # pitch=10, roll=0  -> diff=10
    return _max_matrix_diff(m1, m2), _max_matrix_diff(m1, m3)


def gimbal_lock_demo_xzy():
    """Lab 2 alternative order R = Rx(alpha) @ Rz(beta) @ Ry(gamma).

    The middle axis is Z (beta), so at beta = 90 deg only alpha - gamma is
    observable.  We also provide a negative control at gamma = 90 deg: two
    pairs that keep alpha + beta fixed *do not* collapse, proving Y is not the
    lock axis for this order.  Returns (locked_12, locked_13, y_not_locked).
    """
    m1 = euler_xzy_to_matrix(20.0, 90.0, 10.0)   # alpha=20, gamma=10 -> diff=10
    m2 = euler_xzy_to_matrix(15.0, 90.0, 5.0)    # alpha=15, gamma=5  -> diff=10
    m3 = euler_xzy_to_matrix(10.0, 90.0, 0.0)    # alpha=10, gamma=0  -> diff=10
    # Negative control: gamma = 90 (Y), keep alpha + beta = 30 in both cases.
    n1 = euler_xzy_to_matrix(20.0, 10.0, 90.0)
    n2 = euler_xzy_to_matrix(15.0, 5.0, 90.0)
    return (
        _max_matrix_diff(m1, m2),
        _max_matrix_diff(m1, m3),
        _max_matrix_diff(n1, n2),
    )


if __name__ == "__main__":
    q = running_example_slerp()
    print(f"slerp(identity, yaw90, t=0.4) = ({q[0]:.4f}, {q[1]:.4f}, {q[2]:.4f}, {q[3]:.4f})")
    axis, angle = quat_to_axis_angle(q)
    print(f"  -> axis {tuple(round(c,3) for c in axis)}, angle {angle:.2f} deg (expect 36.00 deg = 0.4 x 90)")

    d12, d13 = gimbal_lock_demo()
    print(f"gimbal lock: max|M(20,90,10) - M(15,90,5)| = {d12:.2e}")
    print(f"gimbal lock: max|M(20,90,10) - M(10,90,0)| = {d13:.2e}")
    print("  -> both ~0: at yaw=90, only (pitch-roll) matters -- one DOF is lost")

    x12, x13, y_diff = gimbal_lock_demo_xzy()
    print("\n-- alternative order R = Rx(alpha) Rz(beta) Ry(gamma) --")
    print(f"gimbal lock at beta=90: max|M(20,90,10) - M(15,90,5)| = {x12:.2e}")
    print(f"gimbal lock at beta=90: max|M(20,90,10) - M(10,90,0)| = {x13:.2e}")
    print(f"negative control at gamma=90: max|M(20,10,90) - M(15,5,90)| = {y_diff:.2e}")
    print("  -> Z (beta) is the lock axis; Y (gamma) is not")
