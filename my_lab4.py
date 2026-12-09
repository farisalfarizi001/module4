"""Lab 1-3 evidence generator for Module 4 (student adaptation).

Run:
    python my_lab4.py

It prints every number the report needs, and writes the full sampled camera
path to data/my_camera_path_samples.csv.  The reference examples and tests are
left untouched; this file only orchestrates the student's own chain/path.
"""
from __future__ import annotations

import csv
import math
import os
import sys

from fk import MY_CHAIN_CM, my_chain_example
from ik import running_example_both
from spline import catmull_rom_point, load_my_camera_path
from quaternion import (
    euler_xzy_to_matrix, gimbal_lock_demo, gimbal_lock_demo_xzy,
    quaternion_drift_demo,
)
from foot_slide_bug import (
    animation_authored_distance_profile, diagnose, foot_slide_at,
    my_correct_root_distance, my_foot_slide_at,
)

HERE = os.path.dirname(os.path.abspath(__file__))


def print_header(title: str) -> None:
    print()
    print("=" * 72)
    print(title)
    print("=" * 72)


def lab1_chain() -> None:
    print_header("LAB 1 - rantai 3-bone sendiri: lampu meja artikulasi (cm)")
    print("Rantai rancangan (bukan hasil ukur objek fisik); angka dapat diganti di fk.py.")
    print()
    print(f"{'link':>4} {'panjang':>8} {'lokal':>8} {'global':>8} "
          f"{'x (cm)':>10} {'y (cm)':>10}")
    positions, angles = my_chain_example()
    print(f"{'base':>4} {'-':>8} {'-':>8} {'-':>8} "
          f"{positions[0][0]:10.3f} {positions[0][1]:10.3f}")
    for i, (bone, point) in enumerate(zip(MY_CHAIN_CM, positions[1:]), start=1):
        print(f"{i:>4} {bone.length:8.1f} {bone.local_angle_deg:8.1f} "
              f"{angles[i - 1]:8.1f} {point[0]:10.3f} {point[1]:10.3f}")

    print("\nHitungan tangan (cos/sin derajat, bukan radian):")
    global_angle = 0.0
    hand_x = hand_y = 0.0
    for i, bone in enumerate(MY_CHAIN_CM, start=1):
        global_angle += bone.local_angle_deg
        rad = math.radians(global_angle)
        dx = bone.length * math.cos(rad)
        dy = bone.length * math.sin(rad)
        hand_x += dx
        hand_y += dy
        print(f"  link {i}: sudut global = {global_angle:6.1f} deg, "
              f"dx = {bone.length:.1f}*cos({global_angle:.1f}) = {dx:8.3f}, "
              f"dy = {bone.length:.1f}*sin({global_angle:.1f}) = {dy:8.3f}")
    print(f"\n  tip tangan = ({hand_x:.3f}, {hand_y:.3f}) cm")
    print(f"  fk.py      = ({positions[-1][0]:.3f}, {positions[-1][1]:.3f}) cm")
    error = math.hypot(hand_x - positions[-1][0], hand_y - positions[-1][1])
    print(f"  error      = {error:.2e} cm")


def lab2_ik() -> None:
    print_header("LAB 2 - IK aturan cosinus: dua solusi cermin, target (4, 1)")
    target, checked = running_example_both()
    d = math.hypot(*target)
    cos_theta2 = (d * d - 3.0 ** 2 - 2.0 ** 2) / (2.0 * 3.0 * 2.0)
    print(f"d = sqrt(4^2+1^2) = {d:.6f}")
    print(f"cos(theta2) = (d^2 - 3^2 - 2^2)/(2*3*2) = {cos_theta2:.6f} = 1/3")
    print(f"theta2 = +/- arccos(1/3) = +/- {math.degrees(math.acos(cos_theta2)):.2f} deg")
    print(f"reachability: |3-2| <= {d:.3f} <= 3+2  ->  {abs(3 - 2) <= d <= 3 + 2}")
    print()
    print(f"{'solusi':<12} {'theta1':>9} {'theta2':>9} {'FK x':>9} {'FK y':>9} {'error':>10}")
    for name, (theta1, theta2, hand, err) in zip(("elbow-up", "elbow-down"), checked):
        print(f"{name:<12} {theta1:9.2f} {theta2:9.2f} "
              f"{hand[0]:9.3f} {hand[1]:9.3f} {err:10.2e}")


def lab2_spline() -> None:
    print_header("LAB 2 - spline Catmull-Rom pada 7 titik kontrol sendiri")
    cps = load_my_camera_path()
    print("control points (x, y, z):")
    for i, p in enumerate(cps):
        print(f"  P{i} = ({p[0]:7.3f}, {p[1]:6.3f}, {p[2]:7.3f})")

    # Reproduce sample_path's segment/t indexing so the CSV is self-describing.
    pts = [cps[0]] + list(cps) + [cps[-1]]
    rows = []
    n_segments = len(pts) - 3
    per_segment = 10
    for seg in range(n_segments):
        p0, p1, p2, p3 = pts[seg], pts[seg + 1], pts[seg + 2], pts[seg + 3]
        steps = per_segment if seg < n_segments - 1 else per_segment + 1
        for i in range(steps):
            t = i / per_segment
            q = catmull_rom_point(p0, p1, p2, p3, t)
            rows.append((len(rows), seg, t, q[0], q[1], q[2]))

    csv_path = os.path.join(HERE, "data", "my_camera_path_samples.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["index", "segment", "t_local", "x", "y", "z"])
        writer.writerows(rows)
    print(f"\n{len(cps)} control points -> {len(rows)} samples; full table: {csv_path}")

    print("\nselected samples:")
    print(f"{'idx':>3} {'seg':>3} {'t':>4} {'x':>8} {'y':>7} {'z':>8}")
    selected = list(range(10)) + [20, 30, 40, 50] + list(range(55, 61))
    for idx in selected:
        _, seg, t, x, y, z = rows[idx]
        print(f"{idx:3d} {seg:3d} {t:4.1f} {x:8.3f} {y:7.3f} {z:8.3f}")


def lab2_gimbal() -> None:
    print_header("LAB 2 - gimbal lock: urutan asli vs urutan alternatif Rx Rz Ry")
    d12, d13 = gimbal_lock_demo()
    print("Urutan asli R = Rz(roll) Ry(yaw) Rx(pitch): sumbu tengah = Y (yaw)")
    print(f"  yaw=90, (pitch,roll)=(20,10) vs (15,5): max diff = {d12:.2e}")
    print(f"  yaw=90, (pitch,roll)=(20,10) vs (10,0): max diff = {d13:.2e}")
    print("  -> hanya pitch-roll yang teramati; satu DOF hilang.")

    x12, x13, y_diff = gimbal_lock_demo_xzy()
    print("\nUrutan alternatif R = Rx(alpha) Rz(beta) Ry(gamma): sumbu tengah = Z (beta)")
    print(f"  beta=90, (alpha,gamma)=(20,10) vs (15,5): max diff = {x12:.2e}")
    print(f"  beta=90, (alpha,gamma)=(20,10) vs (10,0): max diff = {x13:.2e}")
    print(f"  kontrol negatif gamma=90: max diff = {y_diff:.6f}  -> Y bukan sumbu lock")
    print("\nBukti aljabar: pada beta=90, Rx(alpha) Rz(90) Ry(gamma) = Rx(alpha-gamma) Rz(90).")
    m = euler_xzy_to_matrix(20.0, 90.0, 10.0)
    print("  M(20,90,10) =")
    for row in m:
        print("   ", " ".join(f"{v:9.6f}" for v in row))
    print("  elemen [2][0] = sin(10 deg) =", f"{math.sin(math.radians(10.0)):.6f}")


def lab2_foot_slide() -> None:
    print_header("LAB 2 - diagnosis foot-slide dan variasi stride di tengah jalan")
    print("Bug konstan: root 1.5 m/s vs animasi 1.0 m/s")
    print(f"{'t':>4} {'root':>8} {'animasi':>9} {'gap':>8}")
    for t, slide in diagnose(1.5):
        print(f"{t:4.0f} {1.5 * t:8.2f} {1.0 * t:9.2f} {slide:+8.2f}")
    print(f"\nperbaikan: scripted_speed = stride_per_cycle * cycle_rate = 1.0 m/s")
    print(f"  gap pada t=5 s: buggy={foot_slide_at(5.0, 1.5):+.2f} m, "
          f"fixed={foot_slide_at(5.0, 1.0):+.2f} m")

    print("\nStride berubah 1.0 -> 1.4 m/cycle pada t=2.5 s:")
    print(f"{'t':>4} {'animasi':>9} {'root 1.0':>9} {'gap':>8}")
    for t in (0.0, 1.0, 2.0, 2.5, 3.0, 4.0, 5.0):
        print(f"{t:4.1f} {animation_authored_distance_profile(t):9.2f} "
              f"{1.0 * t:9.2f} {my_foot_slide_at(t):+8.2f}")
    gap = my_correct_root_distance(5.0) - animation_authored_distance_profile(5.0)
    print(f"  jika root mengikuti stride animasi: gap t=5 s = {gap:+.2f} m")


def lab2_quat_drift() -> None:
    print_header("LAB 2 - drift norm quaternion tanpa / dengan renormalisasi")
    without, with_renorm = quaternion_drift_demo(steps=20_000, renorm_every=100)
    print(f"  20.000 komposisi tanpa renormalisasi: |norm-1| = {without:.2e}")
    print(f"  20.000 komposisi, renormalisasi tiap 100: |norm-1| = {with_renorm:.2e}")
    print("  slerp() sendiri selalu menormalisasi hasilnya; ini demo untuk komposisi manual.")


if __name__ == "__main__":
    print("Module 4 - student lab evidence")
    print(f"Python: {sys.version.split()[0]}")
    lab1_chain()
    lab2_ik()
    lab2_spline()
    lab2_gimbal()
    lab2_foot_slide()
    lab2_quat_drift()
    print("\nDone. Then run: python tests.py")
