"""Forward kinematics for a planar (2D) bone chain -- from scratch, no engine.

A chain is a list of (length, local_angle_deg) pairs. local_angle_deg is the
joint's rotation *relative to its parent link's direction* (so the chain is a
sequence of composed rotations, exactly like a Godot/Unity bone hierarchy: each
child's global orientation is its parent's orientation plus its own local
rotation). Reproduces the Module 4 running example.
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Bone:
    length: float
    local_angle_deg: float  # relative to the parent link's direction


def forward_kinematics(bones: list[Bone], base=(0.0, 0.0)):
    """Return the joint positions [base, joint1, joint2, ...] and the
    *global* (world) angle of each link, in degrees.

    joint_i = joint_{i-1} + length_i * (cos(theta_i), sin(theta_i))
    theta_i = theta_{i-1} + local_angle_i   (theta_0 = 0)
    """
    x, y = base
    positions = [(x, y)]
    global_angle = 0.0
    global_angles = []
    for bone in bones:
        global_angle += bone.local_angle_deg
        rad = math.radians(global_angle)
        x += bone.length * math.cos(rad)
        y += bone.length * math.sin(rad)
        positions.append((x, y))
        global_angles.append(global_angle)
    return positions, global_angles


def running_example():
    """Module 4 running example: a 2-bone arm, lengths 3 and 2, shoulder at
    the origin, local joint angles 30 deg and 60 deg."""
    bones = [Bone(3.0, 30.0), Bone(2.0, 60.0)]
    positions, angles = forward_kinematics(bones)
    return positions, angles


# ---------------------------------------------------------------------------
# Lab 1/2 student chain: a 3-bone articulated desk lamp, measured in cm.
#
# This is explicitly a *designed* chain, not a measurement of a physical lamp
# (the practicum allows "ukur atau rancang").  The dimensions below are a
# proportional design for a desk lamp.  If you measure a real lamp/arm, replace
# these three lengths and local angles and update MY_CHAIN_EXPECTED in
# tests.py / my_lab4.py.
# Local angles are relative to the parent link, exactly like fk.py's 2-bone
# example: joint 2 bends -55 deg from link 1, and the lamp head bends +70 deg
# from link 2.
# ---------------------------------------------------------------------------
MY_CHAIN_CM = (
    Bone(36.0, 25.0),   # link 1: base -> elbow, local +25 deg
    Bone(28.0, -55.0),  # link 2: elbow -> wrist, local -55 deg
    Bone(14.0, 70.0),   # link 3: wrist -> lamp head, local +70 deg
)


def my_chain_example():
    """Lab 1/2: the student's 3-bone desk-lamp chain, in centimetres.

    Hand-computed cross-check (see LAPORAN_MODUL4.md):
        global angles: 25, -30, 40 deg
        elbow  = (32.627, 15.214) cm
        wrist  = (56.876,  1.214) cm
        tip    = (67.600, 10.213) cm
    """
    return forward_kinematics(list(MY_CHAIN_CM))


if __name__ == "__main__":
    positions, angles = running_example()
    shoulder, elbow, hand = positions
    print(f"shoulder = ({shoulder[0]:.3f}, {shoulder[1]:.3f})")
    print(f"elbow    = ({elbow[0]:.3f}, {elbow[1]:.3f})   global angle = {angles[0]:.1f} deg")
    print(f"hand     = ({hand[0]:.3f}, {hand[1]:.3f})   global angle = {angles[1]:.1f} deg")

    print("\n-- my 3-bone desk-lamp chain (lengths in cm) --")
    positions, angles = my_chain_example()
    labels = ("base", "elbow", "wrist", "tip")
    for i, (label, point) in enumerate(zip(labels, positions)):
        angle_text = f"   global angle = {angles[i - 1]:7.1f} deg" if i > 0 else ""
        print(f"{label:<6} = ({point[0]:7.3f}, {point[1]:7.3f}){angle_text}")
