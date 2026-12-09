"""Module 4 test suite -- every from-scratch example checked against its
hand-worked number. Run: python tests.py -> ALL CHECKS PASSED (N ok)
"""
from __future__ import annotations

import math

from fk import Bone, forward_kinematics, running_example as fk_running_example, my_chain_example
from ik import (
    solve_two_bone_ik, UnreachableTarget,
    running_example as ik_running_example, running_example_both,
)
from spline import (
    catmull_rom_point, sample_path, load_camera_path, load_my_camera_path,
    running_example as spline_running_example,
)
from quaternion import (
    quat_from_axis_angle, slerp, quat_to_axis_angle, gimbal_lock_demo,
    euler_xzy_to_matrix, gimbal_lock_demo_xzy, quaternion_drift_demo,
    running_example_slerp,
)
from foot_slide_bug import (
    foot_slide_at, diagnose, animation_authored_distance_profile,
    my_foot_slide_at, my_correct_root_distance,
)

_checks = 0


def check(name, got, want, tol=1e-6):
    global _checks
    ok = abs(got - want) <= tol if isinstance(want, (int, float)) else got == want
    status = "ok" if ok else "FAIL"
    print(f"[{status}] {name}: got={got!r} want={want!r}")
    assert ok, f"{name}: got {got!r}, want {want!r}"
    _checks += 1


def check_point(name, got, want, tol=1e-3):
    for g, w in zip(got, want):
        check(f"{name} ({w})", g, w, tol)


def test_fk():
    positions, angles = fk_running_example()
    shoulder, elbow, hand = positions
    check_point("E1 fk shoulder", shoulder, (0.0, 0.0))
    check_point("E1 fk elbow", elbow, (2.598, 1.500))
    check_point("E1 fk hand", hand, (2.598, 3.500))
    check("E1 fk elbow global angle", angles[0], 30.0)
    check("E1 fk hand global angle", angles[1], 90.0)


def test_ik():
    theta1, theta2, hand, target = ik_running_example()
    check("E2 ik theta1", theta1, -13.18, tol=0.01)
    check("E2 ik theta2", theta2, 70.53, tol=0.01)
    check_point("E2 ik FK-of-solution", hand, target, tol=1e-9)

    # Unreachable target must raise, not silently clamp.
    try:
        solve_two_bone_ik(1.0, 1.0, (10.0, 0.0))
    except UnreachableTarget:
        pass
    else:
        raise AssertionError("expected UnreachableTarget for a target outside [0,2]")
    print("[ok] unreachable target correctly raises UnreachableTarget")
    global _checks
    _checks += 1


def test_spline():
    q = spline_running_example()
    check_point("E3 catmull-rom q(0.5)", q, (3.0, 1.0))

    cps = load_camera_path()
    check("camera_path.json control point count", len(cps), 5)
    path = sample_path(cps, samples_per_segment=10)
    check_point("camera path starts at first control point", path[0], cps[0], tol=1e-9)
    check_point("camera path ends at last control point", path[-1], cps[-1], tol=1e-9)


def test_quaternion():
    q = running_example_slerp()
    check_point("E4 slerp(id, yaw90, 0.4)", q, (0.9511, 0.0, 0.3090, 0.0), tol=1e-3)
    axis, angle = quat_to_axis_angle(q)
    check("E4 slerp result angle", angle, 36.0, tol=1e-2)

    # slerp at the endpoints must return the endpoints exactly.
    identity = (1.0, 0.0, 0.0, 0.0)
    yaw90 = quat_from_axis_angle((0, 1, 0), 90.0)
    check_point("slerp t=0 -> q0", slerp(identity, yaw90, 0.0), identity, tol=1e-9)
    check_point("slerp t=1 -> q1", slerp(identity, yaw90, 1.0), yaw90, tol=1e-9)

    d12, d13 = gimbal_lock_demo()
    check("gimbal lock: pitch/roll trade-off invisible (pair 1)", d12, 0.0, tol=1e-9)
    check("gimbal lock: pitch/roll trade-off invisible (pair 2)", d13, 0.0, tol=1e-9)


def test_foot_slide_bug():
    buggy = foot_slide_at(5.0, 1.5)
    fixed = foot_slide_at(5.0, 1.0)
    check("foot-slide bug, buggy speed, t=5s", buggy, 2.5)
    check("foot-slide bug, fixed speed, t=5s", fixed, 0.0, tol=1e-9)
    # the gap must grow monotonically over time in the buggy case
    samples = diagnose(1.5)
    diffs = [b[1] - a[1] for a, b in zip(samples, samples[1:])]
    assert all(d > 0 for d in diffs), "foot-slide gap should grow every second in the buggy case"
    print("[ok] foot-slide gap grows monotonically in the buggy case")
    global _checks
    _checks += 1


# ---------------------------------------------------------------------------
# Student additions (Lab 1/2).  These are deliberately separate from E1-E4 so
# the reference checks above still prove the module's original numbers.
# ---------------------------------------------------------------------------
def test_my_chain():
    positions, angles = my_chain_example()
    check_point("Lab1 my chain base", positions[0], (0.0, 0.0))
    check_point("Lab1 my chain elbow", positions[1], (32.627, 15.214))
    check_point("Lab1 my chain wrist", positions[2], (56.876, 1.214))
    check_point("Lab1 my chain tip", positions[3], (67.600, 10.213))
    check("Lab1 my chain global angle 1", angles[0], 25.0)
    check("Lab1 my chain global angle 2", angles[1], -30.0)
    check("Lab1 my chain global angle 3", angles[2], 40.0)


def test_ik_both():
    target, checked = running_example_both()
    up, down = checked
    check("Lab2 IK elbow-up theta1", up[0], -13.18, tol=0.01)
    check("Lab2 IK elbow-up theta2", up[1], 70.53, tol=0.01)
    check("Lab2 IK elbow-down theta1", down[0], 41.25, tol=0.01)
    check("Lab2 IK elbow-down theta2", down[1], -70.53, tol=0.01)
    check("Lab2 IK elbow-down FK error", down[3], 0.0, tol=1e-9)


def test_my_spline():
    cps = load_my_camera_path()
    check("Lab2 my camera path control point count", len(cps), 7)
    path = sample_path(cps, samples_per_segment=10)
    check("Lab2 my camera path sample count", len(path), 61)
    check_point("Lab2 my path starts at first control point", path[0], cps[0], tol=1e-9)
    check_point("Lab2 my path ends at last control point", path[-1], cps[-1], tol=1e-9)
    check_point("Lab2 my path passes control point 4", path[30], cps[3], tol=1e-9)


def test_alt_gimbal():
    d12, d13, y_diff = gimbal_lock_demo_xzy()
    check("Lab2 alt order beta=90 lock pair 1", d12, 0.0, tol=1e-9)
    check("Lab2 alt order beta=90 lock pair 2", d13, 0.0, tol=1e-9)
    check("Lab2 alt order gamma=90 is NOT locked", y_diff, 0.086492, tol=1e-3)
    # Sanity: at beta=90 the matrix reduces to Rx(alpha-gamma) @ Rz(90),
    # whose [2][0] element is sin(alpha-gamma) = sin(10 deg).
    m = euler_xzy_to_matrix(20.0, 90.0, 10.0)
    check("Lab2 alt order matrix[2][0]", m[2][0], math.sin(math.radians(10.0)), tol=1e-9)


def test_quat_drift():
    drift_without, drift_with = quaternion_drift_demo(steps=20_000, renorm_every=100)
    assert drift_without > 1e-13, "unnormalised composition should drift measurably"
    assert drift_with < 1e-15, "periodic normalisation should keep the norm at 1"
    print(f"[ok] quat drift without renormalisation = {drift_without:.2e}")
    print(f"[ok] quat drift with renormalisation    = {drift_with:.2e}")
    global _checks
    _checks += 2


def test_variable_stride():
    check("Lab2 variable stride authored distance at t=5s",
          animation_authored_distance_profile(5.0), 6.0, tol=1e-9)
    check("Lab2 variable stride constant-speed gap at t=5s",
          my_foot_slide_at(5.0), -1.0, tol=1e-9)
    check("Lab2 variable stride follow-the-animation gap at t=5s",
          my_correct_root_distance(5.0) - animation_authored_distance_profile(5.0),
          0.0, tol=1e-9)


if __name__ == "__main__":
    test_fk()
    test_ik()
    test_spline()
    test_quaternion()
    test_foot_slide_bug()
    test_my_chain()
    test_ik_both()
    test_my_spline()
    test_alt_gimbal()
    test_quat_drift()
    test_variable_stride()
    print(f"\nALL CHECKS PASSED ({_checks} ok)")
