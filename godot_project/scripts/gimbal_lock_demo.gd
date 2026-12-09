@tool
extends Node3D
## Module 4 -- Euler (gimbal lock) vs Quaternion (slerp) side by side.
## (@tool: the cubes are drawn in the editor too, standing still there.)
##
## Mirrors quaternion.py's gimbal_lock_demo(): the Euler cube is driven by
## R = Rz(roll) * Ry(yaw) * Rx(pitch), with yaw pinned at 90 deg.  Pitch and
## roll then fight for the same world axis, so only pitch - roll is visible.
## The quaternion cube is driven by slerp and keeps all three degrees of
## freedom.
##
## IMPORTANT Godot pitfall: Node3D.rotation's default Euler order is YXZ, not
## RzRyRx.  Setting `rotation = Vector3(pitch, yaw, roll)` would lock PITCH,
## not yaw.  We therefore build the Basis explicitly with axis-angle
## multiplications, which is unambiguous and matches quaternion.py exactly.

var _euler_cube: MeshInstance3D
var _quat_cube: MeshInstance3D
var _t := 0.0


func _ready() -> void:
	_euler_cube = _make_cube(Vector3(-2, 1.5, 0), Color(0.9, 0.3, 0.2))
	_quat_cube = _make_cube(Vector3(2, 1.5, 0), Color(0.2, 0.7, 0.9))

	# One-time numeric evidence, visible in the Godot Output panel.
	var m1 := euler_z_y_x(20.0, 90.0, 10.0)
	var m2 := euler_z_y_x(15.0, 90.0, 5.0)
	var m3 := euler_z_y_x(10.0, 90.0, 0.0)
	print("Godot RzRyRx yaw=90 lock: max|M1-M2| = ", _max_basis_diff(m1, m2))
	print("Godot RzRyRx yaw=90 lock: max|M1-M3| = ", _max_basis_diff(m1, m3))

	var x1 := euler_x_z_y(20.0, 90.0, 10.0)
	var x2 := euler_x_z_y(15.0, 90.0, 5.0)
	print("Godot RxRzRy beta=90 lock: max|M1-M2| = ", _max_basis_diff(x1, x2))
	var n1 := euler_x_z_y(20.0, 10.0, 90.0)
	var n2 := euler_x_z_y(15.0, 5.0, 90.0)
	print("Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = ", _max_basis_diff(n1, n2))


func _make_cube(pos: Vector3, color: Color) -> MeshInstance3D:
	var mesh_instance := MeshInstance3D.new()
	mesh_instance.mesh = BoxMesh.new()
	mesh_instance.position = pos
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mesh_instance.material_override = mat
	add_child(mesh_instance)
	return mesh_instance


func _process(delta: float) -> void:
	if Engine.is_editor_hint():
		return  # show the cubes in the editor, but only spin them while playing
	_t += delta

	# Euler cube: yaw pinned at 90 deg (the lock condition); pitch and roll
	# both swing but only their difference shows up on screen.
	var pitch := 20.0 * sin(_t)
	var roll := 20.0 * sin(_t) - 10.0  # pitch - roll = 10 deg, constant -> locked
	_euler_cube.basis = euler_z_y_x(pitch, 90.0, roll)

	# Quaternion cube: smooth slerp between two independent orientations,
	# never loses a degree of freedom.
	var q0 := Quaternion(Vector3.UP, deg_to_rad(0.0))
	var q1 := Quaternion(Vector3(1, 1, 0).normalized(), deg_to_rad(120.0))
	var s := (sin(_t) + 1.0) * 0.5
	_quat_cube.basis = Basis(q0.slerp(q1, s))


## R = Rz(roll) * Ry(yaw) * Rx(pitch), the module's original order.
func euler_z_y_x(pitch_deg: float, yaw_deg: float, roll_deg: float) -> Basis:
	var rz := Basis(Vector3(0, 0, 1), deg_to_rad(roll_deg))
	var ry := Basis(Vector3(0, 1, 0), deg_to_rad(yaw_deg))
	var rx := Basis(Vector3(1, 0, 0), deg_to_rad(pitch_deg))
	return rz * ry * rx


## R = Rx(alpha) * Rz(beta) * Ry(gamma), the Lab 2 alternative order.
func euler_x_z_y(alpha_deg: float, beta_deg: float, gamma_deg: float) -> Basis:
	var rx := Basis(Vector3(1, 0, 0), deg_to_rad(alpha_deg))
	var rz := Basis(Vector3(0, 0, 1), deg_to_rad(beta_deg))
	var ry := Basis(Vector3(0, 1, 0), deg_to_rad(gamma_deg))
	return rx * rz * ry


func _max_basis_diff(a: Basis, b: Basis) -> float:
	var max_diff := 0.0
	var ca := [a.x, a.y, a.z]
	var cb := [b.x, b.y, b.z]
	for i in range(3):
		for j in range(3):
			max_diff = maxf(max_diff, absf(ca[i][j] - cb[i][j]))
	return max_diff
