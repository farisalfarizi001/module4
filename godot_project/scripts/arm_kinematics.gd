@tool
extends Node3D
## Module 4 -- forward & inverse kinematics for a 3-bone planar desk-lamp arm.
## (@tool: the arm and its IK target are also drawn in the editor.)
##
## Lab 1/2 chain (same shape as fk.py's MY_CHAIN_CM, scaled 1 unit = 10 cm):
##   link 1: 3.6 units, local +25 deg
##   link 2: 2.8 units, local -55 deg
##   link 3: 1.4 units, local +70 deg
## The FK tip is (6.760, 1.021, 0), matching the hand calculation in
## LAPORAN_MODUL4.md.  Press [Space] to solve the same tip with the analytic
## law-of-cosines IK; the arm should barely move because the target is the FK
## tip, which is the cross-check.
##
## The IK is the 2-bone law of cosines for links 1-2, with link 3's *global*
## direction fixed at `ik_tip_global_angle_deg`.  That is an under-determined
## 3-bone chain reduced to a well-posed problem, not a general 3-bone solver.

@export var link1_length: float = 3.6
@export var link2_length: float = 2.8
@export var link3_length: float = 1.4
@export var link1_angle_deg: float = 25.0
@export var link2_angle_deg: float = -55.0
@export var link3_angle_deg: float = 70.0
@export var ik_target: Vector3 = Vector3(6.760041, 1.021328, 0)
@export var ik_tip_global_angle_deg: float = 40.0

var _link1_mesh: MeshInstance3D
var _link2_mesh: MeshInstance3D
var _link3_mesh: MeshInstance3D
var _target_mesh: MeshInstance3D
var _use_ik := false


func _ready() -> void:
	_link1_mesh = _make_bone(link1_length, Color(0.2, 0.6, 1.0))
	_link2_mesh = _make_bone(link2_length, Color(1.0, 0.6, 0.1))
	_link3_mesh = _make_bone(link3_length, Color(0.9, 0.9, 0.2))
	add_child(_link1_mesh)
	add_child(_link2_mesh)
	add_child(_link3_mesh)

	_target_mesh = MeshInstance3D.new()
	var sphere := SphereMesh.new()
	sphere.radius = 0.15
	sphere.height = 0.3
	_target_mesh.mesh = sphere
	_target_mesh.position = ik_target
	add_child(_target_mesh)

	_apply_fk(link1_angle_deg, link2_angle_deg, link3_angle_deg)
	var solved := solve_three_bone_ik(
		link1_length, link2_length, link3_length,
		Vector2(ik_target.x, ik_target.y), ik_tip_global_angle_deg
	)
	print("3-bone FK angles = ", [link1_angle_deg, link2_angle_deg, link3_angle_deg])
	print("3-bone IK angles = ", solved)


func _make_bone(length: float, color: Color) -> MeshInstance3D:
	var mesh_instance := MeshInstance3D.new()
	var capsule := CapsuleMesh.new()
	capsule.radius = 0.08
	capsule.height = length
	mesh_instance.mesh = capsule
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mesh_instance.material_override = mat
	return mesh_instance


func _unhandled_input(event: InputEvent) -> void:
	if Engine.is_editor_hint():
		return  # the Space toggle is for the running game, not the editor
	if event is InputEventKey and event.pressed and event.keycode == KEY_SPACE:
		_use_ik = not _use_ik
		if _use_ik:
			var angles := solve_three_bone_ik(
				link1_length, link2_length, link3_length,
				Vector2(ik_target.x, ik_target.y), ik_tip_global_angle_deg
			)
			_apply_fk(angles.x, angles.y, angles.z)
			print("IK pose angles = ", angles)
		else:
			_apply_fk(link1_angle_deg, link2_angle_deg, link3_angle_deg)
			print("FK pose angles = ", [link1_angle_deg, link2_angle_deg, link3_angle_deg])


## Same convention as fk.py: local_angle is relative to the parent link.
func _apply_fk(
	local_angle_1_deg: float,
	local_angle_2_deg: float,
	local_angle_3_deg: float
) -> void:
	var global1 := local_angle_1_deg
	var global2 := global1 + local_angle_2_deg
	var global3 := global2 + local_angle_3_deg

	var rad1 := deg_to_rad(global1)
	var joint1 := Vector3(link1_length * cos(rad1), link1_length * sin(rad1), 0)

	var rad2 := deg_to_rad(global2)
	var joint2 := joint1 + Vector3(link2_length * cos(rad2), link2_length * sin(rad2), 0)

	var rad3 := deg_to_rad(global3)
	var tip := joint2 + Vector3(link3_length * cos(rad3), link3_length * sin(rad3), 0)

	# Capsules are authored along +Y; rotate so each points from its start
	# joint to its end joint, and position it at the segment midpoint.
	_place_bone(_link1_mesh, Vector3.ZERO, joint1)
	_place_bone(_link2_mesh, joint1, joint2)
	_place_bone(_link3_mesh, joint2, tip)


func _place_bone(mesh_instance: MeshInstance3D, from: Vector3, to: Vector3) -> void:
	var mid := (from + to) * 0.5
	var dir := (to - from).normalized()
	mesh_instance.position = mid
	if dir.length() > 0.0001:
		mesh_instance.basis = Basis(Quaternion(Vector3.UP, dir))


## Analytic 2-bone IK, law of cosines -- identical formula to ik.py.
## `elbow_up=false` returns the mirrored solution (theta2 negated).
func solve_two_bone_ik(l1: float, l2: float, target: Vector2, elbow_up: bool = true) -> Vector2:
	var d := target.length()
	d = clamp(d, abs(l1 - l2) + 1e-6, l1 + l2 - 1e-6)  # clamp instead of raising, for interactive use

	var cos_theta2 := (d * d - l1 * l1 - l2 * l2) / (2.0 * l1 * l2)
	cos_theta2 = clamp(cos_theta2, -1.0, 1.0)
	var theta2 := rad_to_deg(acos(cos_theta2))
	if not elbow_up:
		theta2 = -theta2

	var angle_to_target := rad_to_deg(atan2(target.y, target.x))
	var theta2_rad := deg_to_rad(theta2)
	var adjust := rad_to_deg(atan2(l2 * sin(theta2_rad), l1 + l2 * cos(theta2_rad)))
	var theta1 := angle_to_target - adjust

	return Vector2(theta1, theta2)


## Reduce the 3-bone chain to 2-bone IK by fixing link 3's global direction.
## target is the desired TIP; wrist_target = target - link3 * tip_direction.
func solve_three_bone_ik(
	l1: float, l2: float, l3: float,
	target: Vector2, tip_global_deg: float
) -> Vector3:
	var tip_dir := Vector2(cos(deg_to_rad(tip_global_deg)), sin(deg_to_rad(tip_global_deg)))
	var wrist_target := target - l3 * tip_dir
	var angles12 := solve_two_bone_ik(l1, l2, wrist_target, false)
	var local3 := tip_global_deg - (angles12.x + angles12.y)
	return Vector3(angles12.x, angles12.y, local3)
