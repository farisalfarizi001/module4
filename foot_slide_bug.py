"""Diagnose-and-fix: root-motion / animation-speed mismatch ("foot sliding").

A walk-cycle clip is *authored* to move the character forward by
STRIDE_PER_CYCLE metres over one full cycle (this is baked into the
animation -- e.g. read from the clip's root-motion curve, or, as here,
computed from the foot's forward excursion). The game code separately
drives the character's root node forward at SCRIPTED_SPEED m/s while the
animation plays at CYCLE_RATE cycles/s.

If SCRIPTED_SPEED != STRIDE_PER_CYCLE * CYCLE_RATE, the root moves faster
(or slower) than the legs are actually covering ground in the animation --
visually the feet slip against the floor ("foot sliding" / "ice skating").
We compute the two displacement curves (root vs. authored-animation) over
time and report the growing gap -- that gap, not a screenshot, is the
"evidence" a marker/automated test can check.
"""
from __future__ import annotations


STRIDE_PER_CYCLE = 1.0   # metres of forward travel the animation clip authored per cycle
CYCLE_RATE = 1.0         # cycles per second the AnimationPlayer plays the clip at


def root_motion_distance(scripted_speed: float, t: float) -> float:
    """Distance the root node has moved by time t, driven by a constant
    scripted speed (what a naive controller does)."""
    return scripted_speed * t


def animation_authored_distance(t: float, stride=STRIDE_PER_CYCLE, rate=CYCLE_RATE) -> float:
    """Distance the *feet* have actually walked by time t, according to the
    animation clip itself (stride length x number of cycles elapsed)."""
    return stride * rate * t


# ---------------------------------------------------------------------------
# Lab 2 extension: the stride changes mid-walk.  A constant scripted speed
# cannot stay in sync; the root must follow the animation's own speed curve.
# Piecewise example: 1.0 m/cycle for 0..2.5 s, then 1.4 m/cycle afterwards.
# ---------------------------------------------------------------------------
MY_STRIDE_EARLY = 1.0
MY_STRIDE_LATE = 1.4
MY_STRIDE_SWITCH_T = 2.5
MY_CYCLE_RATE = 1.0


def animation_authored_distance_profile(
    t: float,
    stride_early: float = MY_STRIDE_EARLY,
    stride_late: float = MY_STRIDE_LATE,
    switch_t: float = MY_STRIDE_SWITCH_T,
    rate: float = MY_CYCLE_RATE,
) -> float:
    """Exact authored distance for a stride that changes once at switch_t."""
    if t <= switch_t:
        return stride_early * rate * t
    return stride_early * rate * switch_t + stride_late * rate * (t - switch_t)


def my_foot_slide_at(t: float, naive_speed: float = 1.0) -> float:
    """Gap when a *constant* scripted speed is used against the changing stride."""
    return naive_speed * t - animation_authored_distance_profile(t)


def my_correct_root_distance(t: float) -> float:
    """Root distance when the controller follows the animation's own stride."""
    return animation_authored_distance_profile(t)


def foot_slide_at(t: float, scripted_speed: float) -> float:
    """The gap between where the root has moved to and where the animation's
    own foot contact says the character should be -- this gap is the visible
    sliding distance."""
    return root_motion_distance(scripted_speed, t) - animation_authored_distance(t)


def diagnose(scripted_speed: float, t_end: float = 5.0, dt: float = 1.0):
    """Report the foot-slide distance at each second up to t_end."""
    samples = []
    t = 0.0
    while t <= t_end + 1e-9:
        samples.append((t, foot_slide_at(t, scripted_speed)))
        t += dt
    return samples


if __name__ == "__main__":
    BUGGY_SPEED = 1.5   # scripted speed does not match the animation's own stride rate
    FIXED_SPEED = STRIDE_PER_CYCLE * CYCLE_RATE  # = 1.0 m/s: matches the animation exactly

    print("-- buggy: scripted_speed = 1.5 m/s, animation authors 1.0 m/s of travel --")
    for t, slide in diagnose(BUGGY_SPEED):
        print(f"  t={t:.0f}s  root={root_motion_distance(BUGGY_SPEED, t):.2f} m"
              f"  animation={animation_authored_distance(t):.2f} m"
              f"  foot-slide={slide:+.2f} m")

    print("\n-- fixed: scripted_speed set to STRIDE_PER_CYCLE * CYCLE_RATE = 1.0 m/s --")
    for t, slide in diagnose(FIXED_SPEED):
        print(f"  t={t:.0f}s  root={root_motion_distance(FIXED_SPEED, t):.2f} m"
              f"  animation={animation_authored_distance(t):.2f} m"
              f"  foot-slide={slide:+.2f} m")

    buggy_final = foot_slide_at(5.0, BUGGY_SPEED)
    fixed_final = foot_slide_at(5.0, FIXED_SPEED)
    print(f"\nfoot-slide after 5 s: buggy = {buggy_final:.2f} m, fixed = {fixed_final:.2f} m")
    assert abs(fixed_final) < 1e-9, "fix should zero the foot-slide gap"
    assert abs(buggy_final) > 2.0, "buggy case should show a large, visible gap"

    print("\n-- Lab 2 extension: stride changes from 1.0 to 1.4 m/cycle at t=2.5 s --")
    for t in (0.0, 1.0, 2.0, 2.5, 3.0, 4.0, 5.0):
        print(f"  t={t:3.1f}s  authored={animation_authored_distance_profile(t):5.2f} m"
              f"  constant-root={root_motion_distance(1.0, t):5.2f} m"
              f"  gap={my_foot_slide_at(t):+5.2f} m")
    follow_gap = my_correct_root_distance(5.0) - animation_authored_distance_profile(5.0)
    print(f"  follow-the-stride gap at t=5 s: {follow_gap:+.2f} m")
