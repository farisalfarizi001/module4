# Hasil Eksekusi & Inspeksi Repositori — Praktikum Grafika Komputer Modul 4

**Tanggal inspeksi:** 10 Desember 2026  
**Direktori proyek:** `/Users/hersanda/SEMESTER 5/GRAFIKA KOMPUTER/Module4`  
**Repo:** Git, branch `main`, HEAD `0eec173`  
**Sifat laporan:** semua output di bawah direkam langsung dari eksekusi di mesin ini; tidak ada angka yang diketik ulang dari laporan. Perintah dijalankan dari root proyek.

> Catatan: file laporan ini sendiri dikecualikan dari pohon direktori dan dari `git status` di bawah agar status repo tetap terbaca sebagai kondisi source, bukan kondisi setelah laporan ditulis.

## 1. Lingkungan & Toolchain

### 1.1 Sistem operasi dan runtime

| Komponen | Nilai |
|---|---|
| OS | macOS (Darwin), `ProductVersion 27.2.1`, build `26B131` |
| Kernel / arsitektur | `Darwin 27.2.0`, `arm64` (Apple Silicon) |
| Hostname | `MacBook-Pro-FARES.local` |
| Python | `Python 3.11.0` di `/Library/Frameworks/Python.framework/Versions/3.11/bin/python3` |
| Godot | `4.7.2.stable.official.ed1daf0bf` |
| Godot binary | `/Users/hersanda/Applications/Godot-4.7.2.app/Contents/MacOS/Godot` |
| Renderer project | `mobile` (fitur project mencantumkan Forward Plus, tetapi renderer runtime memakai mobile; lihat `project.godot`) |
| Dependensi Python inti | Hanya standard library (`math`, `json`, `dataclasses`, `csv`, `os`, `sys`) |
| Dependensi opsional | `matplotlib`/`numpy` hanya untuk regenerasi figur di luar repo ini |

**Perintah versi yang dijalankan:**

```text
$ sw_vers
ProductName:		macOS
ProductVersion:		27.2.1
BuildVersion:		26B131

$ uname -a
Darwin MacBook-Pro-FARES.local 27.2.0 Darwin Kernel Version 27.2.0: Wed Oct 14 23:48:06 PDT 2026; root:xnu-13432.41.4~25/RELEASE_ARM64_T8142 arm64

$ python3 --version
Python 3.11.0

$ "$HOME/Applications/Godot-4.7.2.app/Contents/MacOS/Godot" --version
4.7.2.stable.official.ed1daf0bf
```

### 1.2 Git dan status working tree

```text
$ git log --oneline --decorate -n 5
0eec173 (HEAD -> main) feat(modul4): tombol sekali-klik untuk membuka dashboard
66abe0e revert(modul4): dashboard kembali tanpa embed visual 3D
6e73bb3 docs(modul4): nyatakan eksplisit bahwa rantai 3-bone adalah rancangan
97fde51 feat(modul4): tampilkan visual 3D langsung di dashboard
e0ff05b fix(modul4): dashboard jujur saat build Web tidak disertakan

$ git status --short
?? godot_project/build/screenshots/01_spline_camera.png.import
?? godot_project/build/screenshots/02_overview_after_C.png.import
?? godot_project/build/screenshots/03_arm_after_Space.png.import
?? godot_project/build/screenshots/04_foot_fix_after_F.png.import

$ git diff --stat
(kosong)

$ git diff --cached --stat
(kosong)
```

Catatan: selain laporan ini, empat file `*.png.import` di `godot_project/build/screenshots/` berstatus untracked. File itu dibuat otomatis oleh Godot saat mengimpor screenshot; bukan kode aplikasi dan tidak memengaruhi build. Tidak ada perubahan pada file yang sudah di-track.

### 1.3 Struktur direktori dan file saat ini

Pohon berikut diambil dengan mengecualikan `.git/`, `.godot/`, `__pycache__/`, `.DS_Store`, dan file laporan ini. Ukuran dalam byte. Build Web dan ZIP distribusi tetap ditampilkan karena keduanya ada di working tree.

```text
├── data
│   ├── camera_path.json  (317 B)
│   ├── my_camera_path.json  (472 B)
│   ├── my_camera_path_samples.csv  (2,827 B)
│   └── my_lab4_output.txt  (5,459 B)
├── dist
│   ├── Module4_Hersanda_lengkap.zip  (11,253,995 B)
│   ├── Module4_Hersanda_submission.zip  (3,684,380 B)
│   └── Module4_Hersanda_web_build.zip  (10,273,526 B)
├── godot_project
│   ├── build
│   │   ├── screenshots
│   │   │   ├── 01_spline_camera.png  (42,799 B)
│   │   │   ├── 01_spline_camera.png.import  (970 B)
│   │   │   ├── 02_overview_after_C.png  (21,715 B)
│   │   │   ├── 02_overview_after_C.png.import  (979 B)
│   │   │   ├── 03_arm_after_Space.png  (21,562 B)
│   │   │   ├── 03_arm_after_Space.png.import  (975 B)
│   │   │   ├── 04_foot_fix_after_F.png  (19,494 B)
│   │   │   ├── 04_foot_fix_after_F.png.import  (978 B)
│   │   │   └── keyboard_test.log  (1,456 B)
│   │   └── web
│   │       ├── index.apple-touch-icon.png  (11,944 B)
│   │       ├── index.apple-touch-icon.png.import  (980 B)
│   │       ├── index.audio.position.worklet.js  (2,973 B)
│   │       ├── index.audio.worklet.js  (7,298 B)
│   │       ├── index.html  (5,449 B)
│   │       ├── index.icon.png  (5,700 B)
│   │       ├── index.icon.png.import  (944 B)
│   │       ├── index.js  (279,815 B)
│   │       ├── index.pck  (20,456 B)
│   │       ├── index.png  (21,443 B)
│   │       ├── index.png.import  (929 B)
│   │       └── index.wasm  (39,514,754 B)
│   ├── data
│   │   ├── camera_path.json  (463 B)
│   │   └── my_camera_path.json  (472 B)
│   ├── scenes
│   │   └── Main.tscn  (1,980 B)
│   ├── scripts
│   │   ├── arm_kinematics.gd  (5,749 B)
│   │   ├── arm_kinematics.gd.uid  (18 B)
│   │   ├── foot_slide_demo.gd  (7,335 B)
│   │   ├── foot_slide_demo.gd.uid  (19 B)
│   │   ├── gimbal_lock_demo.gd  (3,697 B)
│   │   ├── gimbal_lock_demo.gd.uid  (20 B)
│   │   ├── spline_camera.gd  (4,116 B)
│   │   ├── spline_camera.gd.uid  (20 B)
│   │   ├── temple_blockout.gd  (1,618 B)
│   │   └── temple_blockout.gd.uid  (20 B)
│   ├── export_presets.cfg  (805 B)
│   ├── PREDIKSI_LAB3.md  (4,450 B)
│   ├── project.godot  (789 B)
│   └── VERIFIKASI.md  (7,128 B)
├── .gitignore  (115 B)
├── Buka Dashboard.command  (1,022 B)
├── dashboard.html  (33,157 B)
├── fk.py  (3,677 B)
├── foot_slide_bug.py  (5,270 B)
├── ik.py  (4,029 B)
├── LAPORAN_MODUL4.html  (2,157,055 B)
├── LAPORAN_MODUL4.md  (33,772 B)
├── LAPORAN_MODUL4.pdf  (1,076,408 B)
├── make_dashboard.py  (18,576 B)
├── my_lab4.py  (7,798 B)
├── quaternion.py  (7,955 B)
├── README.md  (13,866 B)
├── requirements.txt  (372 B)
├── spline.py  (4,002 B)
└── tests.py  (7,596 B)
```

**Ringkasan ukuran:**

```text
$ du -sh . .git godot_project godot_project/build/web
72M	.
2.9M	.git
 41M	godot_project
 38M	godot_project/build/web
```

**Interpretasi singkat:** proyek terdiri dari (a) lima modul Python from-scratch + `tests.py` + `my_lab4.py`, (b) data JSON/CSV, (c) project Godot 4 dengan lima skrip GDScript, (d) build Web 39,5 MB (`index.wasm`), (e) laporan PDF/Markdown, dan (f) tiga ZIP di `dist/`.

## 2. Output Eksekusi Skrip Python & Pengujian

Semua perintah dijalankan berurutan dari root proyek pada 10 Desember 2026. Tidak ada `stderr` yang berisi error; semua exit code 0. Output di bawah adalah stdout apa adanya (hanya newline akhir file yang dirapikan).

### 2.1 Ringkasan exit code

| Perintah | Exit | Baris stdout | Baris stderr | Status |
|---|---|---|---|---|
| `python3 fk.py` | 0 | 9 | 0 | Tidak ada |
| `python3 ik.py` | 0 | 9 | 0 | Tidak ada |
| `python3 spline.py` | 0 | 14 | 0 | Tidak ada |
| `python3 quaternion.py` | 0 | 11 | 0 | Tidak ada |
| `python3 foot_slide_bug.py` | 0 | 27 | 0 | Tidak ada |
| `python3 tests.py` | 0 | 78 | 0 | Tidak ada |
| `python3 my_lab4.py` | 0 | 126 | 0 | Tidak ada |

### 2.2 `python3 fk.py`

```text
shoulder = (0.000, 0.000)
elbow    = (2.598, 1.500)   global angle = 30.0 deg
hand     = (2.598, 3.500)   global angle = 90.0 deg

-- my 3-bone desk-lamp chain (lengths in cm) --
base   = (  0.000,   0.000)
elbow  = ( 32.627,  15.214)   global angle =    25.0 deg
wrist  = ( 56.876,   1.214)   global angle =   -30.0 deg
tip    = ( 67.600,  10.213)   global angle =    40.0 deg
```

### 2.3 `python3 ik.py`

```text
target       = (4.000, 1.000)
theta1 (shoulder) = -13.18 deg
theta2 (elbow)    = 70.53 deg
FK(theta1,theta2) = (4.000, 1.000)  <- should match target
position error    = 4.44e-16

-- both mirror solutions for the same target (lab 2 fix) --
elbow-up   theta1=  -13.18 deg  theta2=   70.53 deg  FK=(4.000,1.000)  error=4.44e-16
elbow-down theta1=   41.25 deg  theta2=  -70.53 deg  FK=(4.000,1.000)  error=1.11e-16
```

### 2.4 `python3 spline.py`

```text
q(0.5) on segment P1->P2 = (3.000, 1.000)
camera_path.json: 5 control points -> 41 sampled points
path start = (8.000, 3.000, 0.000)
path end   = (-8.000, 3.000, 0.000)

my_camera_path.json: 7 control points -> 61 sampled points
my path start = (9.000, 3.000, 0.000)
my path end   = (-9.000, 3.000, 0.000)
first 5 sampled points:
  [00] t=0.0  (  9.000,  3.000,   0.000)
  [01] t=0.1  (  8.938,  3.046,   0.273)
  [02] t=0.2  (  8.869,  3.105,   0.631)
  [03] t=0.3  (  8.793,  3.176,   1.057)
  [04] t=0.4  (  8.705,  3.256,   1.534)
```

### 2.5 `python3 quaternion.py`

```text
slerp(identity, yaw90, t=0.4) = (0.9511, 0.0000, 0.3090, 0.0000)
  -> axis (0.0, 1.0, 0.0), angle 36.00 deg (expect 36.00 deg = 0.4 x 90)
gimbal lock: max|M(20,90,10) - M(15,90,5)| = 1.11e-16
gimbal lock: max|M(20,90,10) - M(10,90,0)| = 1.06e-17
  -> both ~0: at yaw=90, only (pitch-roll) matters -- one DOF is lost

-- alternative order R = Rx(alpha) Rz(beta) Ry(gamma) --
gimbal lock at beta=90: max|M(20,90,10) - M(15,90,5)| = 1.11e-16
gimbal lock at beta=90: max|M(20,90,10) - M(10,90,0)| = 1.06e-17
negative control at gamma=90: max|M(20,10,90) - M(15,5,90)| = 8.65e-02
  -> Z (beta) is the lock axis; Y (gamma) is not
```

### 2.6 `python3 foot_slide_bug.py`

```text
-- buggy: scripted_speed = 1.5 m/s, animation authors 1.0 m/s of travel --
  t=0s  root=0.00 m  animation=0.00 m  foot-slide=+0.00 m
  t=1s  root=1.50 m  animation=1.00 m  foot-slide=+0.50 m
  t=2s  root=3.00 m  animation=2.00 m  foot-slide=+1.00 m
  t=3s  root=4.50 m  animation=3.00 m  foot-slide=+1.50 m
  t=4s  root=6.00 m  animation=4.00 m  foot-slide=+2.00 m
  t=5s  root=7.50 m  animation=5.00 m  foot-slide=+2.50 m

-- fixed: scripted_speed set to STRIDE_PER_CYCLE * CYCLE_RATE = 1.0 m/s --
  t=0s  root=0.00 m  animation=0.00 m  foot-slide=+0.00 m
  t=1s  root=1.00 m  animation=1.00 m  foot-slide=+0.00 m
  t=2s  root=2.00 m  animation=2.00 m  foot-slide=+0.00 m
  t=3s  root=3.00 m  animation=3.00 m  foot-slide=+0.00 m
  t=4s  root=4.00 m  animation=4.00 m  foot-slide=+0.00 m
  t=5s  root=5.00 m  animation=5.00 m  foot-slide=+0.00 m

foot-slide after 5 s: buggy = 2.50 m, fixed = 0.00 m

-- Lab 2 extension: stride changes from 1.0 to 1.4 m/cycle at t=2.5 s --
  t=0.0s  authored= 0.00 m  constant-root= 0.00 m  gap=+0.00 m
  t=1.0s  authored= 1.00 m  constant-root= 1.00 m  gap=+0.00 m
  t=2.0s  authored= 2.00 m  constant-root= 2.00 m  gap=+0.00 m
  t=2.5s  authored= 2.50 m  constant-root= 2.50 m  gap=+0.00 m
  t=3.0s  authored= 3.20 m  constant-root= 3.00 m  gap=-0.20 m
  t=4.0s  authored= 4.60 m  constant-root= 4.00 m  gap=-0.60 m
  t=5.0s  authored= 6.00 m  constant-root= 5.00 m  gap=-1.00 m
  follow-the-stride gap at t=5 s: +0.00 m
```

### 2.7 `python3 tests.py` — output lengkap 76 pemeriksaan

```text
[ok] E1 fk shoulder (0.0): got=0.0 want=0.0
[ok] E1 fk shoulder (0.0): got=0.0 want=0.0
[ok] E1 fk elbow (2.598): got=2.598076211353316 want=2.598
[ok] E1 fk elbow (1.5): got=1.4999999999999998 want=1.5
[ok] E1 fk hand (2.598): got=2.598076211353316 want=2.598
[ok] E1 fk hand (3.5): got=3.5 want=3.5
[ok] E1 fk elbow global angle: got=30.0 want=30.0
[ok] E1 fk hand global angle: got=90.0 want=90.0
[ok] E2 ik theta1: got=-13.178679239299779 want=-13.18
[ok] E2 ik theta2: got=70.52877936550931 want=70.53
[ok] E2 ik FK-of-solution (4.0): got=3.9999999999999996 want=4.0
[ok] E2 ik FK-of-solution (1.0): got=1.0 want=1.0
[ok] unreachable target correctly raises UnreachableTarget
[ok] E3 catmull-rom q(0.5) (3.0): got=3.0 want=3.0
[ok] E3 catmull-rom q(0.5) (1.0): got=1.0 want=1.0
[ok] camera_path.json control point count: got=5 want=5
[ok] camera path starts at first control point (8.0): got=8.0 want=8.0
[ok] camera path starts at first control point (3.0): got=3.0 want=3.0
[ok] camera path starts at first control point (0.0): got=0.0 want=0.0
[ok] camera path ends at last control point (-8.0): got=-8.0 want=-8.0
[ok] camera path ends at last control point (3.0): got=3.0 want=3.0
[ok] camera path ends at last control point (0.0): got=0.0 want=0.0
[ok] E4 slerp(id, yaw90, 0.4) (0.9511): got=0.9510565162951536 want=0.9511
[ok] E4 slerp(id, yaw90, 0.4) (0.0): got=0.0 want=0.0
[ok] E4 slerp(id, yaw90, 0.4) (0.309): got=0.3090169943749474 want=0.309
[ok] E4 slerp(id, yaw90, 0.4) (0.0): got=0.0 want=0.0
[ok] E4 slerp result angle: got=35.99999999999997 want=36.0
[ok] slerp t=0 -> q0 (1.0): got=1.0 want=1.0
[ok] slerp t=0 -> q0 (0.0): got=0.0 want=0.0
[ok] slerp t=0 -> q0 (0.0): got=0.0 want=0.0
[ok] slerp t=0 -> q0 (0.0): got=0.0 want=0.0
[ok] slerp t=1 -> q1 (0.7071067811865476): got=0.7071067811865476 want=0.7071067811865476
[ok] slerp t=1 -> q1 (0.0): got=0.0 want=0.0
[ok] slerp t=1 -> q1 (0.7071067811865475): got=0.7071067811865475 want=0.7071067811865475
[ok] slerp t=1 -> q1 (0.0): got=0.0 want=0.0
[ok] gimbal lock: pitch/roll trade-off invisible (pair 1): got=1.1102230246251565e-16 want=0.0
[ok] gimbal lock: pitch/roll trade-off invisible (pair 2): got=1.0632884247878856e-17 want=0.0
[ok] foot-slide bug, buggy speed, t=5s: got=2.5 want=2.5
[ok] foot-slide bug, fixed speed, t=5s: got=0.0 want=0.0
[ok] foot-slide gap grows monotonically in the buggy case
[ok] Lab1 my chain base (0.0): got=0.0 want=0.0
[ok] Lab1 my chain base (0.0): got=0.0 want=0.0
[ok] Lab1 my chain elbow (32.627): got=32.6270803333194 want=32.627
[ok] Lab1 my chain elbow (15.214): got=15.21425742266518 want=15.214
[ok] Lab1 my chain wrist (56.876): got=56.87579163928368 want=56.876
[ok] Lab1 my chain wrist (1.214): got=1.214257422665181 want=1.214
[ok] Lab1 my chain tip (67.6): got=67.60041384294938 want=67.6
[ok] Lab1 my chain tip (10.213): got=10.21328395827673 want=10.213
[ok] Lab1 my chain global angle 1: got=25.0 want=25.0
[ok] Lab1 my chain global angle 2: got=-30.0 want=-30.0
[ok] Lab1 my chain global angle 3: got=40.0 want=40.0
[ok] Lab2 IK elbow-up theta1: got=-13.178679239299779 want=-13.18
[ok] Lab2 IK elbow-up theta2: got=70.52877936550931 want=70.53
[ok] Lab2 IK elbow-down theta1: got=41.25116617515273 want=41.25
[ok] Lab2 IK elbow-down theta2: got=-70.52877936550931 want=-70.53
[ok] Lab2 IK elbow-down FK error: got=1.1102230246251565e-16 want=0.0
[ok] Lab2 my camera path control point count: got=7 want=7
[ok] Lab2 my camera path sample count: got=61 want=61
[ok] Lab2 my path starts at first control point (9.0): got=9.0 want=9.0
[ok] Lab2 my path starts at first control point (3.0): got=3.0 want=3.0
[ok] Lab2 my path starts at first control point (0.0): got=0.0 want=0.0
[ok] Lab2 my path ends at last control point (-9.0): got=-9.0 want=-9.0
[ok] Lab2 my path ends at last control point (3.0): got=3.0 want=3.0
[ok] Lab2 my path ends at last control point (0.0): got=0.0 want=0.0
[ok] Lab2 my path passes control point 4 (0.0): got=0.0 want=0.0
[ok] Lab2 my path passes control point 4 (4.5): got=4.5 want=4.5
[ok] Lab2 my path passes control point 4 (9.0): got=9.0 want=9.0
[ok] Lab2 alt order beta=90 lock pair 1: got=1.1102230246251565e-16 want=0.0
[ok] Lab2 alt order beta=90 lock pair 2: got=1.0632884247878856e-17 want=0.0
[ok] Lab2 alt order gamma=90 is NOT locked: got=0.08649243491927217 want=0.086492
[ok] Lab2 alt order matrix[2][0]: got=0.17364817766693033 want=0.17364817766693033
[ok] quat drift without renormalisation = 4.48e-13
[ok] quat drift with renormalisation    = 0.00e+00
[ok] Lab2 variable stride authored distance at t=5s: got=6.0 want=6.0
[ok] Lab2 variable stride constant-speed gap at t=5s: got=-1.0 want=-1.0
[ok] Lab2 variable stride follow-the-animation gap at t=5s: got=0.0 want=0.0

ALL CHECKS PASSED (76 ok)
```

**Hasil:** `ALL CHECKS PASSED (76 ok)` — 40 pemeriksaan acuan modul + 36 pemeriksaan tambahan Lab 1–2. Exit code 0.


### 2.8 `python3 my_lab4.py` — bukti Lab 1–2 (eksekusi tambahan)

Skrip ini tidak diminta secara eksplisit di daftar enam perintah, tetapi ia adalah generator bukti Lab 1–2 yang dipakai laporan dan menulis CSV 61 sampel. Output lengkapnya disertakan agar angka FK, IK, spline, gimbal, dan foot-slide dapat diaudit dari satu tempat.

```text
Module 4 - student lab evidence
Python: 3.11.0

========================================================================
LAB 1 - rantai 3-bone sendiri: lampu meja artikulasi (cm)
========================================================================
Rantai rancangan (bukan hasil ukur objek fisik); angka dapat diganti di fk.py.

link  panjang    lokal   global     x (cm)     y (cm)
base        -        -        -      0.000      0.000
   1     36.0     25.0     25.0     32.627     15.214
   2     28.0    -55.0    -30.0     56.876      1.214
   3     14.0     70.0     40.0     67.600     10.213

Hitungan tangan (cos/sin derajat, bukan radian):
  link 1: sudut global =   25.0 deg, dx = 36.0*cos(25.0) =   32.627, dy = 36.0*sin(25.0) =   15.214
  link 2: sudut global =  -30.0 deg, dx = 28.0*cos(-30.0) =   24.249, dy = 28.0*sin(-30.0) =  -14.000
  link 3: sudut global =   40.0 deg, dx = 14.0*cos(40.0) =   10.725, dy = 14.0*sin(40.0) =    8.999

  tip tangan = (67.600, 10.213) cm
  fk.py      = (67.600, 10.213) cm
  error      = 0.00e+00 cm

========================================================================
LAB 2 - IK aturan cosinus: dua solusi cermin, target (4, 1)
========================================================================
d = sqrt(4^2+1^2) = 4.123106
cos(theta2) = (d^2 - 3^2 - 2^2)/(2*3*2) = 0.333333 = 1/3
theta2 = +/- arccos(1/3) = +/- 70.53 deg
reachability: |3-2| <= 4.123 <= 3+2  ->  True

solusi          theta1    theta2      FK x      FK y      error
elbow-up        -13.18     70.53     4.000     1.000   4.44e-16
elbow-down       41.25    -70.53     4.000     1.000   1.11e-16

========================================================================
LAB 2 - spline Catmull-Rom pada 7 titik kontrol sendiri
========================================================================
control points (x, y, z):
  P0 = (  9.000,  3.000,   0.000)
  P1 = (  7.794,  3.750,   4.500)
  P2 = (  4.500,  4.299,   7.794)
  P3 = (  0.000,  4.500,   9.000)
  P4 = ( -4.500,  4.299,   7.794)
  P5 = ( -7.794,  3.750,   4.500)
  P6 = ( -9.000,  3.000,   0.000)

7 control points -> 61 samples; full table: /Users/hersanda/SEMESTER 5/GRAFIKA KOMPUTER/Module4/data/my_camera_path_samples.csv

selected samples:
idx seg    t        x       y        z
  0   0  0.0    9.000   3.000    0.000
  1   0  0.1    8.938   3.046    0.273
  2   0  0.2    8.869   3.105    0.631
  3   0  0.3    8.793   3.176    1.057
  4   0  0.4    8.705   3.256    1.534
  5   0  0.5    8.603   3.341    2.044
  6   0  0.6    8.485   3.428    2.571
  7   0  0.7    8.347   3.516    3.097
  8   0  0.8    8.188   3.601    3.605
  9   0  0.9    8.005   3.680    4.079
 20   2  0.0    4.500   4.299    7.794
 30   3  0.0    0.000   4.500    9.000
 40   4  0.0   -4.500   4.299    7.794
 50   5  0.0   -7.794   3.750    4.500
 55   5  0.5   -8.603   3.341    2.044
 56   5  0.6   -8.705   3.256    1.534
 57   5  0.7   -8.793   3.176    1.057
 58   5  0.8   -8.869   3.105    0.631
 59   5  0.9   -8.938   3.046    0.273
 60   5  1.0   -9.000   3.000    0.000

========================================================================
LAB 2 - gimbal lock: urutan asli vs urutan alternatif Rx Rz Ry
========================================================================
Urutan asli R = Rz(roll) Ry(yaw) Rx(pitch): sumbu tengah = Y (yaw)
  yaw=90, (pitch,roll)=(20,10) vs (15,5): max diff = 1.11e-16
  yaw=90, (pitch,roll)=(20,10) vs (10,0): max diff = 1.06e-17
  -> hanya pitch-roll yang teramati; satu DOF hilang.

Urutan alternatif R = Rx(alpha) Rz(beta) Ry(gamma): sumbu tengah = Z (beta)
  beta=90, (alpha,gamma)=(20,10) vs (15,5): max diff = 1.11e-16
  beta=90, (alpha,gamma)=(20,10) vs (10,0): max diff = 1.06e-17
  kontrol negatif gamma=90: max diff = 0.086492  -> Y bukan sumbu lock

Bukti aljabar: pada beta=90, Rx(alpha) Rz(90) Ry(gamma) = Rx(alpha-gamma) Rz(90).
  M(20,90,10) =
     0.000000 -1.000000  0.000000
     0.984808  0.000000 -0.173648
     0.173648  0.000000  0.984808
  elemen [2][0] = sin(10 deg) = 0.173648

========================================================================
LAB 2 - diagnosis foot-slide dan variasi stride di tengah jalan
========================================================================
Bug konstan: root 1.5 m/s vs animasi 1.0 m/s
   t     root   animasi      gap
   0     0.00      0.00    +0.00
   1     1.50      1.00    +0.50
   2     3.00      2.00    +1.00
   3     4.50      3.00    +1.50
   4     6.00      4.00    +2.00
   5     7.50      5.00    +2.50

perbaikan: scripted_speed = stride_per_cycle * cycle_rate = 1.0 m/s
  gap pada t=5 s: buggy=+2.50 m, fixed=+0.00 m

Stride berubah 1.0 -> 1.4 m/cycle pada t=2.5 s:
   t   animasi  root 1.0      gap
 0.0      0.00      0.00    +0.00
 1.0      1.00      1.00    +0.00
 2.0      2.00      2.00    +0.00
 2.5      2.50      2.50    +0.00
 3.0      3.20      3.00    -0.20
 4.0      4.60      4.00    -0.60
 5.0      6.00      5.00    -1.00
  jika root mengikuti stride animasi: gap t=5 s = +0.00 m

========================================================================
LAB 2 - drift norm quaternion tanpa / dengan renormalisasi
========================================================================
  20.000 komposisi tanpa renormalisasi: |norm-1| = 4.48e-13
  20.000 komposisi, renormalisasi tiap 100: |norm-1| = 0.00e+00
  slerp() sendiri selalu menormalisasi hasilnya; ini demo untuk komposisi manual.

Done. Then run: python tests.py
```

### 2.9 Perbedaan dari referensi/starter dan catatan error

Tidak ada error runtime. Repository memakai Git; `git diff` dan `git diff --cached` kosong karena seluruh perubahan source yang di-track sudah di-commit (laporan ini sendiri belum di-track). Perbedaan dari contoh referensi tercatat di `README.md` bagian “Student adaptation” dan dirangkum berikut.

| Area | Referensi/starter | Adaptasi mahasiswa di repo ini |
|---|---|---|
| FK (`fk.py`) | Contoh 2-bone: panjang 3 dan 2, sudut 30°/60° | Ditambah `MY_CHAIN_CM` 3-bone rancangan 36/28/14 cm, sudut +25°/−55°/+70°; contoh 2-bone tetap utuh |
| IK (`ik.py`) | Satu solusi elbow-up + verifikasi FK | Ditambah `elbow_up=False`, `solve_two_bone_ik_both()`, `UnreachableTarget` untuk target di luar jangkauan |
| Spline (`spline.py`) | 5 titik `data/camera_path.json` | Ditambah 7 titik `data/my_camera_path.json` dan `load_my_camera_path()`; 61 sampel |
| Quaternion (`quaternion.py`) | Urutan `Rz Ry Rx`, slerp, demo gimbal lock | Ditambah urutan alternatif `Rx Rz Ry`, kontrol negatif Y, `quat_mul`, `quat_norm`, `quat_normalize`, demo drift |
| Foot-slide (`foot_slide_bug.py`) | Kecepatan root konstan vs stride animasi konstan | Ditambah profil stride berubah 1.0 → 1.4 m/cycle pada t=2.5 s |
| Tes (`tests.py`) | 40 pemeriksaan acuan | Menjadi 76 pemeriksaan (36 tambahan Lab 1–2) |
| Godot | Project referensi 2-bone/5 titik | Lengan 3-bone skala 1 unit = 10 cm, path 7 titik, toggle F, Basis Euler eksplisit |

Selain itu, `data/camera_path.json` dan `godot_project/data/camera_path.json` memiliki titik kontrol yang identik; satu-satunya perbedaan adalah teks `_comment` (salinan untuk `res://`). `data/my_camera_path.json` identik dengan salinan Godot-nya. Ini dicek dengan `diff`; detailnya ada di §3.3.

## 3. Detail Implementasi & Parameter Kode Saat Ini (A1–A4)

Pemetaan bagian: **A1** = FK dan rantai bone (`fk.py`), **A2** = IK aturan cosinus (`ik.py`), **A3** = spline Catmull–Rom dan jalur kamera (`spline.py`), **A4** = quaternion/slerp dan gimbal lock (`quaternion.py`), ditambah tugas diagnosis foot-slide (`foot_slide_bug.py`) sebagai bagian lanjutan.

### 3.1 A1 — FK & Rantai Bone (`fk.py`)

`Bone` menyimpan `length` dan `local_angle_deg`. Sudut lokal adalah rotasi terhadap arah link induk, bukan terhadap sumbu X dunia. `forward_kinematics()` menjumlahkan sudut lokal menjadi sudut global lalu mengakumulasi vektor tiap link:

```text
θ_i^global = Σ_{k=1..i} θ_k^local
j_i = j_{i-1} + l_i · (cos θ_i^global, sin θ_i^global)
j_0 = base (default (0, 0))
```

**Rantai kustom 3-bone** (didefinisikan sebagai `MY_CHAIN_CM`):

```text
MY_CHAIN_CM = (
    Bone(36.0, 25.0),   # link 1: base -> elbow, local +25 deg
    Bone(28.0, -55.0),  # link 2: elbow -> wrist, local -55 deg
    Bone(14.0, 70.0),   # link 3: wrist -> lamp head, local +70 deg
)
```

Rantai ini adalah **rancangan (designed chain)**, bukan hasil pengukuran lampu fisik. Tidak ada klaim ukuran objek nyata; modul memberi opsi “ukur atau rancang”.

| Link | Panjang (cm) | Sudut lokal | Sudut global | Ujung joint (x, y) cm |
|---|---|---|---|---|
| 1 — pangkal → siku | 36.0 | +25.0° | +25.0° | (32.627, 15.214) |
| 2 — siku → pergelangan | 28.0 | −55.0° | −30.0° | (56.876, 1.214) |
| 3 — pergelangan → kepala | 14.0 | +70.0° | +40.0° | (67.600, 10.213) |

**Nilai presisi penuh** (dari `tests.py`, bukan pembulatan):

| Joint | x (cm) | y (cm) |
|---|---|---|
| base | 0.0 | 0.0 |
| elbow | 32.6270803333194 | 15.21425742266518 |
| wrist | 56.87579163928368 | 1.214257422665181 |
| tip | 67.60041384294938 | 10.21328395827673 |

**Contoh acuan 2-bone yang tetap dipertahankan** (`python3 fk.py`, bagian pertama):

```text
shoulder = (0.000, 0.000)
elbow    = (2.598, 1.500)   global angle = 30.0 deg
hand     = (2.598, 3.500)   global angle = 90.0 deg
```

Panjang 36/28/14 cm dipilih agar total jangkauan 78 cm; proporsional untuk lampu meja dan cukup memperlihatkan tekukan siku serta kepala lampu. Sudut global 25°, −30°, 40° konsisten dengan penjumlahan sudut lokal.

### 3.2 A2 — IK (`ik.py`)

Target contoh: `(4, 1)`, panjang link `l1 = 3`, `l2 = 2`. Rumus yang dipakai:

```text
d = hypot(tx, ty)
cos θ2 = (d² − l1² − l2²) / (2·l1·l2)
θ2 = ± arccos(cos θ2)          # + elbow-up, − elbow-down
θ1 = atan2(ty, tx) − atan2(l2·sin θ2, l1 + l2·cos θ2)
```

**Reachability:** target harus berada di `[|l1−l2|, l1+l2]`; jika tidak, `UnreachableTarget` dilempar. Untuk (3,2), rentangnya `[1, 5]` dan `d = 4.123106`.

**Demonstrasi langsung reachability (dijalankan terpisah):**

```text
(10.0, 0.0) -> UnreachableTarget: target at distance 10.000 is outside [1.000, 5.000]
(0.5, 0.0) -> UnreachableTarget: target at distance 0.500 is outside [1.000, 5.000]
(5.0, 0.0) -> (0.0, 0.0)
```

**Dua solusi cermin** untuk target `(4,1)` — keduanya diverifikasi dengan FK:

| Solusi | θ1 (deg) | θ2 (deg) | FK (x, y) | Error posisi |
|---|---|---|---|---|
| elbow-up | −13.18 | +70.53 | (4.000, 1.000) | 4.44e−16 |
| elbow-down | +41.25 | −70.53 | (4.000, 1.000) | 1.11e−16 |

Sudut presisi penuh dari `tests.py`: elbow-up `θ1 = −13.178679239299779`, `θ2 = 70.52877936550931`; elbow-down `θ1 = 41.25116617515273`, `θ2 = −70.52877936550931`. `cos θ2 = 1/3`, sehingga `θ2 = ±70.53°`.

Di Godot, `solve_two_bone_ik()` memakai `clamp(d, |l1−l2|+1e-6, l1+l2−1e-6)` alih-alih melempar exception, karena dipakai interaktif. Python tetap memakai `UnreachableTarget`. `solve_three_bone_ik()` mereduksi rantai 3-bone menjadi 2-bone dengan memfiksasi arah global link 3 (`ik_tip_global_angle_deg = 40°`), lalu menghitung `wrist_target = target − l3·tip_dir`.

### 3.3 A3 — Spline (`spline.py` & `data/camera_path.json`)

Catmull–Rom seragam (`tau = 0.5`) dievaluasi langsung tanpa library. Untuk empat titik kontrol `P0, P1, P2, P3`, segmen `P1 → P2`:

```text
q(t) = 0.5 · [ 2P1 + (−P0 + P2)t + (2P0 − 5P1 + 4P2 − P3)t²
              + (−P0 + 3P1 − 3P2 + P3)t³ ]
```

Titik ujung di-clamp dengan menduplikasi titik kontrol pertama dan terakhir, sehingga kurva mulai tepat di `P0` dan berakhir tepat di `Pn`. Contoh acuan: `q(0.5) = (3.000, 1.000)` pada segmen `P1 → P2`.

**`data/camera_path.json` — 5 titik kontrol (referensi):**

```json
{
  "_comment": "5 control points on a semicircular flyover around the Pusaka3D temple, radius 8, height 3, angles 0/45/90/135/180 deg -- deterministic, no RNG.",
  "control_points": [
    [8.000, 3.0, 0.000],
    [5.657, 3.0, 5.657],
    [0.000, 3.0, 8.000],
    [-5.657, 3.0, 5.657],
    [-8.000, 3.0, 0.000]
  ]
}
```

**`data/my_camera_path.json` — 7 titik kontrol (kustom):**

```json
{
  "_comment": "Lab 2 student camera path: 7 control points on a 180-degree flyover around Pusaka3D, radius 9, base height 3, with a 1.5-unit height bump at the middle. Deterministic, no RNG. Samples: 7 points -> 61 points at samples_per_segment=10.",
  "control_points": [
    [9.000, 3.000, 0.000],
    [7.794, 3.750, 4.500],
    [4.500, 4.299, 7.794],
    [0.000, 4.500, 9.000],
    [-4.500, 4.299, 7.794],
    [-7.794, 3.750, 4.500],
    [-9.000, 3.000, 0.000]
  ]
}
```

**Daftar titik kontrol dalam bentuk tabel:**

| Path | Index | x | y | z |
|---|---|---|---|---|
| referensi | 0 | 8.000 | 3.000 | 0.000 |
| referensi | 1 | 5.657 | 3.000 | 5.657 |
| referensi | 2 | 0.000 | 3.000 | 8.000 |
| referensi | 3 | -5.657 | 3.000 | 5.657 |
| referensi | 4 | -8.000 | 3.000 | 0.000 |
| kustom | 0 | 9.000 | 3.000 | 0.000 |
| kustom | 1 | 7.794 | 3.750 | 4.500 |
| kustom | 2 | 4.500 | 4.299 | 7.794 |
| kustom | 3 | 0.000 | 4.500 | 9.000 |
| kustom | 4 | -4.500 | 4.299 | 7.794 |
| kustom | 5 | -7.794 | 3.750 | 4.500 |
| kustom | 6 | -9.000 | 3.000 | 0.000 |

**Jumlah sampel:** `camera_path.json` 5 titik → 41 sampel; `my_camera_path.json` 7 titik → 61 sampel (10 sampel per segmen, segmen terakhir +1 titik akhir). Path referensi mulai `(8.000, 3.000, 0.000)` dan berakhir `(−8.000, 3.000, 0.000)`. Path kustom mulai `(9.000, 3.000, 0.000)` dan berakhir `(−9.000, 3.000, 0.000)`.

**Tabel lengkap 61 sampel path kustom** (dari `data/my_camera_path_samples.csv`, 6 angka desimal; CSV mentah memuat nilai penuh):

| index | segment | t_local | x | y | z |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0.0 | 9.000000 | 3.000000 | 0.000000 |
| 1 | 0 | 0.1 | 8.937639 | 3.045530 | 0.273177 |
| 2 | 0 | 0.2 | 8.869392 | 3.105216 | 0.631296 |
| 3 | 0 | 0.3 | 8.792613 | 3.176206 | 1.057239 |
| 4 | 0 | 0.4 | 8.704656 | 3.255648 | 1.533888 |
| 5 | 0 | 0.5 | 8.602875 | 3.340688 | 2.044125 |
| 6 | 0 | 0.6 | 8.484624 | 3.428472 | 2.570832 |
| 7 | 0 | 0.7 | 8.347257 | 3.516149 | 3.096891 |
| 8 | 0 | 0.8 | 8.188128 | 3.600864 | 3.605184 |
| 9 | 0 | 0.9 | 8.004591 | 3.679766 | 4.078593 |
| 10 | 1 | 0.0 | 7.794000 | 3.750000 | 4.500000 |
| 11 | 1 | 0.1 | 7.554591 | 3.814607 | 4.887639 |
| 12 | 1 | 0.2 | 7.288128 | 3.878232 | 5.269392 |
| 13 | 1 | 0.3 | 6.997257 | 3.940436 | 5.642613 |
| 14 | 1 | 0.4 | 6.684624 | 4.000776 | 6.004656 |
| 15 | 1 | 0.5 | 6.352875 | 4.058813 | 6.352875 |
| 16 | 1 | 0.6 | 6.004656 | 4.114104 | 6.684624 |
| 17 | 1 | 0.7 | 5.642613 | 4.166209 | 6.997257 |
| 18 | 1 | 0.8 | 5.269392 | 4.214688 | 7.288128 |
| 19 | 1 | 0.9 | 4.887639 | 4.259099 | 7.554591 |
| 20 | 2 | 0.0 | 4.500000 | 4.299000 | 7.794000 |
| 21 | 2 | 0.1 | 4.098843 | 4.335003 | 8.010018 |
| 22 | 2 | 0.2 | 3.677184 | 4.367904 | 8.207424 |
| 23 | 2 | 0.3 | 3.238641 | 4.397541 | 8.385246 |
| 24 | 2 | 0.4 | 2.786832 | 4.423752 | 8.542512 |
| 25 | 2 | 0.5 | 2.325375 | 4.446375 | 8.678250 |
| 26 | 2 | 0.6 | 1.857888 | 4.465248 | 8.791488 |
| 27 | 2 | 0.7 | 1.387989 | 4.480209 | 8.881254 |
| 28 | 2 | 0.8 | 0.919296 | 4.491096 | 8.946576 |
| 29 | 2 | 0.9 | 0.455427 | 4.497747 | 8.986482 |
| 30 | 3 | 0.0 | 0.000000 | 4.500000 | 9.000000 |
| 31 | 3 | 0.1 | -0.455427 | 4.497747 | 8.986482 |
| 32 | 3 | 0.2 | -0.919296 | 4.491096 | 8.946576 |
| 33 | 3 | 0.3 | -1.387989 | 4.480209 | 8.881254 |
| 34 | 3 | 0.4 | -1.857888 | 4.465248 | 8.791488 |
| 35 | 3 | 0.5 | -2.325375 | 4.446375 | 8.678250 |
| 36 | 3 | 0.6 | -2.786832 | 4.423752 | 8.542512 |
| 37 | 3 | 0.7 | -3.238641 | 4.397541 | 8.385246 |
| 38 | 3 | 0.8 | -3.677184 | 4.367904 | 8.207424 |
| 39 | 3 | 0.9 | -4.098843 | 4.335003 | 8.010018 |
| 40 | 4 | 0.0 | -4.500000 | 4.299000 | 7.794000 |
| 41 | 4 | 0.1 | -4.887639 | 4.259099 | 7.554591 |
| 42 | 4 | 0.2 | -5.269392 | 4.214688 | 7.288128 |
| 43 | 4 | 0.3 | -5.642613 | 4.166210 | 6.997257 |
| 44 | 4 | 0.4 | -6.004656 | 4.114104 | 6.684624 |
| 45 | 4 | 0.5 | -6.352875 | 4.058813 | 6.352875 |
| 46 | 4 | 0.6 | -6.684624 | 4.000776 | 6.004656 |
| 47 | 4 | 0.7 | -6.997257 | 3.940436 | 5.642613 |
| 48 | 4 | 0.8 | -7.288128 | 3.878232 | 5.269392 |
| 49 | 4 | 0.9 | -7.554591 | 3.814607 | 4.887639 |
| 50 | 5 | 0.0 | -7.794000 | 3.750000 | 4.500000 |
| 51 | 5 | 0.1 | -8.004591 | 3.679765 | 4.078593 |
| 52 | 5 | 0.2 | -8.188128 | 3.600864 | 3.605184 |
| 53 | 5 | 0.3 | -8.347257 | 3.516148 | 3.096891 |
| 54 | 5 | 0.4 | -8.484624 | 3.428472 | 2.570832 |
| 55 | 5 | 0.5 | -8.602875 | 3.340688 | 2.044125 |
| 56 | 5 | 0.6 | -8.704656 | 3.255648 | 1.533888 |
| 57 | 5 | 0.7 | -8.792613 | 3.176207 | 1.057239 |
| 58 | 5 | 0.8 | -8.869392 | 3.105216 | 0.631296 |
| 59 | 5 | 0.9 | -8.937639 | 3.045530 | 0.273177 |
| 60 | 5 | 1.0 | -9.000000 | 3.000000 | 0.000000 |

Segmen 0–4 masing-masing berisi 10 sampel; segmen 5 berisi 11 karena titik akhir disertakan. Indeks 30 tepat jatuh di titik kontrol keempat `(0.000, 4.500, 9.000)`, diverifikasi oleh `tests.py`.

**Perbedaan salinan JSON:** `data/camera_path.json` dan `godot_project/data/camera_path.json` memiliki `control_points` yang sama. Perbedaannya hanya `_comment`: salinan Godot menambahkan catatan bahwa file itu adalah COPY untuk `res://` dan harus dijaga identik. `data/my_camera_path.json` identik dengan salinan Godot.

### 3.4 A4 — Quaternion & Gimbal Lock (`quaternion.py`)

Urutan Euler yang dipakai ada dua:

1. **Urutan asli** `R = Rz(roll) · Ry(yaw) · Rx(pitch)` — aplikasi intrinsik X→Y→Z; sumbu tengah adalah **Y (yaw)**.
2. **Urutan alternatif** `R = Rx(alpha) · Rz(beta) · Ry(gamma)` — aplikasi Y→Z→X; sumbu tengah adalah **Z (beta)**.

**Slerp:** `slerp(identity, yaw90, t=0.4)` menghasilkan kuaternion `(0.9511, 0.0000, 0.3090, 0.0000)`, yaitu rotasi **36.00°** tentang sumbu **+Y** (0.4 × 90° = 36°). Ini menunjukkan slerp linear terhadap sudut untuk dua rotasi yang berbagi sumbu. `t=0` dan `t=1` mengembalikan endpoint secara eksak.

**Bukti numerik gimbal lock (Python double):**

| Kasus | Pasangan sudut | max abs(M1 − M2) |
|---|---|---|
| RzRyRx, yaw = 90° | (pitch, roll) = (20,10) vs (15,5) | 1.11e−16 |
| RzRyRx, yaw = 90° | (pitch, roll) = (20,10) vs (10,0) | 1.06e−17 |
| RxRzRy, beta = 90° | (alpha, gamma) = (20,10) vs (15,5) | 1.11e−16 |
| RxRzRy, beta = 90° | (alpha, gamma) = (20,10) vs (10,0) | 1.06e−17 |
| RxRzRy, gamma = 90° (kontrol negatif Y) | (alpha, beta) = (20,10) vs (15,5) | 8.65e−2 |

Pada `yaw = 90°` (urutan asli), hanya `pitch − roll` yang teramati; pada `beta = 90°` (urutan alternatif), hanya `alpha − gamma`. Kontrol negatif `gamma = 90°` memberi selisih `0.086492`, jadi Y bukan sumbu lock untuk urutan alternatif. Bukti aljabar: pada `beta = 90°`, `Rx(alpha) Rz(90) Ry(gamma) = Rx(alpha − gamma) Rz(90)`.

**Matriks alternatif pada (alpha, beta, gamma) = (20°, 90°, 10°):**

```text
 0.000000  -1.000000   0.000000
 0.984808   0.000000  -0.173648
 0.173648   0.000000   0.984808

elemen [2][0] = sin(10°) = 0.173648
```

**Renormalisasi quaternion:** `quat_mul`, `quat_norm`, dan `quat_normalize` tersedia. Demo 20.000 komposisi rotasi kecil menghasilkan drift norm `|norm − 1| = 4.48e−13` tanpa renormalisasi, dan `0.00e+00` bila dinormalisasi setiap 100 komposisi. `slerp()` sendiri selalu menormalisasi hasilnya; demo drift adalah untuk komposisi manual.

**Fungsi yang tersedia:** `quat_from_axis_angle`, `quat_dot`, `quat_scale`, `quat_add`, `quat_negate`, `slerp`, `quat_to_axis_angle`, `quat_mul`, `quat_norm`, `quat_normalize`, `quaternion_drift_demo`, `euler_xyz_to_matrix`, `euler_xzy_to_matrix`, `gimbal_lock_demo`, `gimbal_lock_demo_xzy`.

### 3.5 Tambahan — Foot-Sliding (`foot_slide_bug.py`)

Konstanta modul dan nilai demo di blok `__main__`:

```text
STRIDE_PER_CYCLE = 1.0   # meter jarak maju yang ditanam di animasi per cycle
CYCLE_RATE       = 1.0   # cycle per detik
BUGGY_SPEED      = 1.5   # hanya untuk demo bug
FIXED_SPEED      = STRIDE_PER_CYCLE * CYCLE_RATE = 1.0  # kecepatan benar

root_distance(t)      = scripted_speed * t
animation_distance(t) = stride_per_cycle * cycle_rate * t
gap(t)                = root_distance(t) - animation_distance(t)
```

**Tabel gap demo buggy (1.5 m/s) vs fixed (1.0 m/s):**

| t (s) | root buggy (m) | animasi (m) | gap buggy (m) | root fixed (m) | gap fixed (m) |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.00 | +0.00 | 0.00 | +0.00 |
| 1 | 1.50 | 1.00 | +0.50 | 1.00 | +0.00 |
| 2 | 3.00 | 2.00 | +1.00 | 2.00 | +0.00 |
| 3 | 4.50 | 3.00 | +1.50 | 3.00 | +0.00 |
| 4 | 6.00 | 4.00 | +2.00 | 4.00 | +0.00 |
| 5 | 7.50 | 5.00 | +2.50 | 5.00 | +0.00 |

**Status kode:** perbaikan sudah ada, bukan bug yang dibiarkan. `BUGGY_SPEED = 1.5` hanya dipakai untuk memperagakan gejala; `FIXED_SPEED = 1.0` adalah nilai yang benar, dan program melakukan `assert` bahwa gap fixed nol serta gap buggy > 2 m pada t = 5 s. Di scene Godot, `scripted_speed` default tetap 1.5 untuk demo; tekan **F** untuk beralih ke 1.0 dan me-restart walker.

**Ekstensi stride berubah** (Lab 2): stride 1.0 m/cycle sampai t = 2.5 s, lalu 1.4 m/cycle. Root dengan kecepatan konstan 1.0 m/s tidak lagi mengikuti animasi; root yang mengikuti stride animasi tetap memiliki gap nol.

| t (s) | authored (m) | root konstan 1.0 (m) | gap (m) |
|---|---|---|---|
| 0.0 | 0.00 | 0.00 | +0.00 |
| 1.0 | 1.00 | 1.00 | +0.00 |
| 2.0 | 2.00 | 2.00 | +0.00 |
| 2.5 | 2.50 | 2.50 | +0.00 |
| 3.0 | 3.20 | 3.00 | −0.20 |
| 4.0 | 4.60 | 4.00 | −0.60 |
| 5.0 | 6.00 | 5.00 | −1.00 |

`follow-the-stride gap` pada t = 5 s = **+0.00 m**. Ini menunjukkan bahwa solusi yang benar bukan sekadar mengganti satu konstanta, tetapi mengikuti kurva kecepatan animasi (atau memakai root motion).

## 4. Konfigurasi Scene & Skrip Godot 4 (`godot_project/`)

### 4.1 `project.godot`

```ini
; Engine configuration file.
; It's best edited using the editor UI and not directly,
; since the parameters that go here are not all obvious.
;
; Format:
;   [section] ; section goes between []
;   param=value ; assign values to parameters

config_version=5

[animation]

compatibility/default_parent_skeleton_in_mesh_instance_3d=true

[application]

config/name="Pusaka3D Temple Tour"
config/description="Module 4 reference project: FK/IK arm demo, Catmull-Rom camera fly-through of the Pusaka3D temple, and a walking figure used for the foot-slide diagnose-and-fix task."
run/main_scene="res://scenes/Main.tscn"
config/features=PackedStringArray("4.7", "Forward Plus")

[rendering]

renderer/rendering_method="mobile"
environment/defaults/default_clear_color=Color(0.06, 0.08, 0.12, 1)
```

**Ringkasan:** project bernama `Pusaka3D Temple Tour`, main scene `res://scenes/Main.tscn`, fitur `4.7` + `Forward Plus`, renderer `mobile`, clear color `Color(0.06, 0.08, 0.12, 1)`. `config_version=5` (format Godot 4).

### 4.2 `scenes/Main.tscn` — node dan parameter

```ini
[gd_scene load_steps=6 format=3]

[ext_resource type="Script" path="res://scripts/arm_kinematics.gd" id="1_arm"]
[ext_resource type="Script" path="res://scripts/spline_camera.gd" id="2_path"]
[ext_resource type="Script" path="res://scripts/foot_slide_demo.gd" id="3_walker"]
[ext_resource type="Script" path="res://scripts/temple_blockout.gd" id="4_temple"]
[ext_resource type="Script" path="res://scripts/gimbal_lock_demo.gd" id="5_gimbal"]

[node name="Main" type="Node3D"]

[node name="DirectionalLight3D" type="DirectionalLight3D" parent="."]
transform = Transform3D(0.7, -0.5, 0.5, 0, 0.7, 0.7, -0.7, -0.5, 0.5, 4, 8, 4)
shadow_enabled = true

[node name="OverviewCamera" type="Camera3D" parent="."]
transform = Transform3D(1, 0, 0, 0, 0.85, 0.53, 0, -0.53, 0.85, 0, 6, 14)

[node name="Arm" type="Node3D" parent="."]
transform = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, -9, 0, 5)
script = ExtResource("1_arm")
link1_length = 3.6
link2_length = 2.8
link3_length = 1.4
link1_angle_deg = 25.0
link2_angle_deg = -55.0
link3_angle_deg = 70.0
ik_target = Vector3(6.760041, 1.021328, 0)
ik_tip_global_angle_deg = 40.0

[node name="CameraPath" type="Path3D" parent="."]
script = ExtResource("2_path")
control_points_json = "res://data/my_camera_path.json"
seconds_per_lap = 14.0
samples_per_segment = 10
look_target = Vector3(0, 2, 0)

[node name="PathFollow3D" type="PathFollow3D" parent="CameraPath"]
rotation_mode = 0
loop = true

[node name="PathCamera" type="Camera3D" parent="CameraPath/PathFollow3D"]
current = true

[node name="Walker" type="Node3D" parent="."]
transform = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, -5, 0, 4.6)
script = ExtResource("3_walker")
scripted_speed = 1.5
stride_per_cycle = 1.0
cycle_rate = 1.0
loop_seconds = 8.0

[node name="TempleBlockout" type="Node3D" parent="."]
script = ExtResource("4_temple")

[node name="GimbalLockDemo" type="Node3D" parent="."]
transform = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 6.5)
script = ExtResource("5_gimbal")
```

**Tabel node:**

| Node | Tipe | Parent | Konfigurasi utama |
|---|---|---|---|
| Main | Node3D | — | Root scene |
| DirectionalLight3D | DirectionalLight3D | Main | `Transform3D(0.7, -0.5, 0.5, 0, 0.7, 0.7, -0.7, -0.5, 0.5, 4, 8, 4)`; `shadow_enabled = true` |
| OverviewCamera | Camera3D | Main | Posisi `(0, 6, 14)`, pitch −32°; bukan kamera aktif default |
| Arm | Node3D | Main | Posisi `(−9, 0, 5)`; script `arm_kinematics.gd`; 3 link 3.6/2.8/1.4 unit; sudut 25/−55/70°; target IK `(6.760041, 1.021328, 0)`; tip global 40° |
| CameraPath | Path3D | Main | Script `spline_camera.gd`; `res://data/my_camera_path.json`; 14 s/lap; 10 sampel/segmen; look target `(0,2,0)` |
| PathFollow3D | PathFollow3D | CameraPath | `rotation_mode = 0`, `loop = true` |
| PathCamera | Camera3D | CameraPath/PathFollow3D | `current = true` (kamera default) |
| Walker | Node3D | Main | Posisi `(−5, 0, 4.6)`; script `foot_slide_demo.gd`; speed 1.5; stride 1.0; rate 1.0; loop 8 s |
| TempleBlockout | Node3D | Main | Script `temple_blockout.gd`; candi prosedural |
| GimbalLockDemo | Node3D | Main | Posisi `(0, 0, 6.5)`; script `gimbal_lock_demo.gd`; dua kubus + log numerik |

**Aset/rig:** tidak ada file model eksternal (`.obj`/`.glb`) atau tekstur yang dirujuk scene. Seluruh geometri dibuat prosedural di `_ready()` dengan primitive Godot: `CapsuleMesh` untuk bone lengan, `SphereMesh` untuk joint/target/kepala, `BoxMesh` untuk kubus/tier candi, `CylinderMesh` untuk batang tubuh dan spire. Ini membuat scene mandiri tanpa dependensi binary. Semua skrip memakai `@tool` agar terlihat di editor, dengan guard `Engine.is_editor_hint()` agar animasi/input hanya aktif saat play.

### 4.3 `scripts/arm_kinematics.gd` — FK/IK 3-bone

Export utama: `link1_length=3.6`, `link2_length=2.8`, `link3_length=1.4`, `link1_angle_deg=25.0`, `link2_angle_deg=-55.0`, `link3_angle_deg=70.0`, `ik_target=Vector3(6.760041, 1.021328, 0)`, `ik_tip_global_angle_deg=40.0`. Skala 1 unit = 10 cm, jadi ini sama dengan rantai 36/28/14 cm.

Alur: `_ready()` membuat tiga capsule mesh, sphere target radius 0.15, menerapkan FK, lalu mencetak sudut FK dan hasil IK. `_apply_fk()` menjumlahkan sudut lokal menjadi global dan menempatkan tiap capsule dari joint awal ke joint akhir memakai `Basis(Quaternion(Vector3.UP, dir))`. Tekan **Space** untuk toggle IK/FK; IK memakai `solve_three_bone_ik()` yang mereduksi link 3 dengan arah global tetap 40°.

**Potongan inti `_apply_fk()` dan `solve_three_bone_ik()`:**

```text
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

	_place_bone(_link1_mesh, Vector3.ZERO, joint1)
	_place_bone(_link2_mesh, joint1, joint2)
	_place_bone(_link3_mesh, joint2, tip)

func solve_three_bone_ik(
	l1: float, l2: float, l3: float,
	target: Vector2, tip_global_deg: float
) -> Vector3:
	var tip_dir := Vector2(cos(deg_to_rad(tip_global_deg)), sin(deg_to_rad(tip_global_deg)))
	var wrist_target := target - l3 * tip_dir
	var angles12 := solve_two_bone_ik(l1, l2, wrist_target, false)
	var local3 := tip_global_deg - (angles12.x + angles12.y)
	return Vector3(angles12.x, angles12.y, local3)
```

Catatan: di Godot, `solve_two_bone_ik()` meng-clamp `d` ke rentang yang aman untuk pemakaian interaktif, bukan melempar `UnreachableTarget` seperti versi Python. Sudut yang dicetak headless: FK `[25.0, -55.0, 70.0]`, IK `(24.99999, -55.0, 70.00001)`.

### 4.4 `scripts/spline_camera.gd` — kamera Catmull–Rom

Default `control_points_json = "res://data/my_camera_path.json"`, `seconds_per_lap = 14.0`, `samples_per_segment = 10`, `look_target = Vector3(0, 2, 0)`. `_ready()` memuat JSON, membangun `Curve3D` dari sampel Catmull–Rom yang formulanya sama dengan `spline.py`, lalu mengambil `PathFollow3D` dan `PathCamera`. `_process(delta)` memajukan `progress_ratio = fmod(_t + delta/seconds_per_lap, 1.0)` dan memanggil `_camera.look_at(look_target, Vector3.UP)`. Tekan **C** untuk beralih ke `OverviewCamera` dan kembali. Jika JSON tidak ditemukan, ada fallback 7 titik yang sama.

**Potongan inti sampling dan pergerakan:**

```text
func _process(delta: float) -> void:
	if Engine.is_editor_hint():
		return  # build the path in the editor, but only fly it while playing
	if _follow == null or curve == null or curve.get_baked_length() <= 0.0:
		return
	_t = fmod(_t + delta / seconds_per_lap, 1.0)
	_follow.progress_ratio = _t
	if _camera != null:
		_camera.look_at(look_target, Vector3.UP)

func _catmull_rom_point(p0, p1, p2, p3, t: float) -> Vector3:
	var t2 := t * t
	var t3 := t2 * t
	var term1 := p1 * 2.0
	var term2 := (p2 - p0) * t
	var term3 := (p0 * 2.0 - p1 * 5.0 + p2 * 4.0 - p3) * t2
	var term4 := (-p0 + p1 * 3.0 - p2 * 3.0 + p3) * t3
	return (term1 + term2 + term3 + term4) * 0.5
```

### 4.5 `scripts/foot_slide_demo.gd` — walker dan footfall marker

Export: `scripted_speed = 1.5`, `stride_per_cycle = 1.0`, `cycle_rate = 1.0`, `loop_seconds = 8.0`. `_ready()` menyimpan `_buggy_speed = scripted_speed` dan `_fixed_speed = stride_per_cycle * cycle_rate`, lalu mencetak `foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0`. Tekan **F** untuk toggle `_use_fix`, mengganti `scripted_speed` menjadi 1.0, dan me-restart walker. Marker dijatuhkan setiap setengah cycle; warnanya merah jika `|slide| > 0.05 m`, hijau jika tidak. Jadi default scene sengaja buggy untuk demonstrasi, dan perbaikan tersedia lewat F. Tinggi figur sekitar 1.8 m; hips di y=0.95; sudut gait memakai `sin`/`cos` fase dan `TAU * cycle_rate * _t`.

**Potongan inti marker dan toggle:**

```text
func _unhandled_input(event: InputEvent) -> void:
	if Engine.is_editor_hint():
		return
	if event is InputEventKey and event.pressed and event.keycode == KEY_F:
		_use_fix = not _use_fix
		scripted_speed = _fixed_speed if _use_fix else _buggy_speed
		_restart()
		print("foot-slide fix = ", _use_fix, ", scripted_speed = ", scripted_speed)

func _drop_footfall(t: float) -> void:
	var marker := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = Vector3(0.3, 0.02, 0.15)
	marker.mesh = box
	# Where the animation's own stride says the foot should be planted,
	# alternating left and right foot.
	var animated_x: float = stride_per_cycle * cycle_rate * t
	var side := 1.0 if _step % 2 == 0 else -1.0
	_step += 1
	marker.position = Vector3(animated_x, 0.01, 0.12 * side)
	var mat := StandardMaterial3D.new()
	var slide: float = scripted_speed * t - animated_x
	mat.albedo_color = Color(0.9, 0.2, 0.2) if abs(slide) > 0.05 else Color(0.2, 0.9, 0.3)
	marker.material_override = mat
	_markers.add_child.call_deferred(marker)
```

### 4.6 `scripts/gimbal_lock_demo.gd` — Euler vs quaternion

Skrip membuat dua kubus: merah di `(−2, 1.5, 0)` untuk Euler, biru di `(2, 1.5, 0)` untuk quaternion. Kubus Euler memakai `yaw` tetap 90°, `pitch = 20·sin(t)`, `roll = 20·sin(t) − 10` sehingga `pitch − roll = 10°`; kubus quaternion memakai `q0.slerp(q1, s)` dengan `q1` rotasi 120° tentang `(1,1,0)` ternormalisasi. `_ready()` mencetak empat bukti numerik. Penting: `Node3D.rotation` default Godot adalah **YXZ**, bukan `RzRyRx`; karena itu `Basis` dibangun eksplisit agar urutannya sama dengan Python.

**Potongan inti urutan Euler eksplisit:**

```text
func euler_z_y_x(pitch_deg, yaw_deg, roll_deg) -> Basis:
    var rz := Basis(Vector3(0, 0, 1), deg_to_rad(roll_deg))
    var ry := Basis(Vector3(0, 1, 0), deg_to_rad(yaw_deg))
    var rx := Basis(Vector3(1, 0, 0), deg_to_rad(pitch_deg))
    return rz * ry * rx

func euler_x_z_y(alpha_deg, beta_deg, gamma_deg) -> Basis:
    var rx := Basis(Vector3(1, 0, 0), deg_to_rad(alpha_deg))
    var rz := Basis(Vector3(0, 0, 1), deg_to_rad(beta_deg))
    var ry := Basis(Vector3(0, 1, 0), deg_to_rad(gamma_deg))
    return rx * rz * ry
```

### 4.7 `scripts/temple_blockout.gd` — candi prosedural

Membangun empat tier box dan satu spire kerucut, tanpa file eksternal:

| Tier | Ukuran (x,y,z) | Posisi y | Warna |
|---|---|---|---|
| 1 | (6.0, 1.0, 6.0) | 0.5 | (0.55, 0.50, 0.45) |
| 2 | (4.5, 1.0, 4.5) | 1.5 | (0.50, 0.45, 0.40) |
| 3 | (3.0, 1.2, 3.0) | 2.6 | (0.45, 0.40, 0.38) |
| 4 | (1.6, 1.4, 1.6) | 3.9 | (0.40, 0.35, 0.35) |
| Spire | Cylinder: top 0.05, bottom 0.6, height 1.2 | 5.2 | (0.75, 0.62, 0.20) |

Semua mesh tidak diberi owner sehingga tidak disimpan ke `Main.tscn`; mesh dibangun ulang setiap scene dibuka/dijalankan. Ini memenuhi aturan “deterministic generator, no binary asset” dan memudahkan penggantian dengan model `.obj`/`.glb` dari Modul 3.

### 4.8 Bukti eksekusi Godot headless

Perintah: `Godot --headless --path godot_project --quit-after 300`. Exit code **0**, tanpa error. Output lengkap:

```text
Godot Engine v4.7.2.stable.official.ed1daf0bf - https://godotengine.org

3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
```

**Perbandingan presisi Python vs Godot:** `Basis` Godot memakai float32, jadi nilai “nol” adalah orde `1e−8` (epsilon float32), bukan `1e−16` seperti Python double. Kontrol negatif Y tetap `0.0864924415946`, sekitar 1,9 juta kali lebih besar dari pasangan lock, sehingga Y jelas bukan sumbu lock untuk urutan alternatif.

| Pemeriksaan | Prediksi Python (double) | Hasil Godot (float32) |
|---|---|---|
| RzRyRx yaw=90, pasangan 1 | 1.11e−16 | 4.47e−8 |
| RzRyRx yaw=90, pasangan 2 | 1.06e−17 | 2.98e−8 |
| RxRzRy beta=90, pasangan 1 | 1.11e−16 | 4.47e−8 |
| RxRzRy gamma=90 (kontrol negatif) | 0.086492 | 0.0864924 |

`gdlint` tidak terpasang di PATH mesin ini, jadi lint GDScript tidak dijalankan; validasi yang tersedia adalah eksekusi headless 300 frame dengan exit 0 dan tanpa error. Build Web yang ada di `godot_project/build/web/` adalah artefak 9 Desember 2026 (tidak diekspor ulang pada inspeksi ini); ukurannya `index.wasm` 39.514.754 byte, `index.pck` 20.456 byte, `index.js` 279.815 byte, `index.html` 5.449 byte.

### 4.9 Prediksi Lab 3 dan bukti build Web

`PREDIKSI_LAB3.md` mencatat prediksi sebelum scene diuji: sumbu lock urutan asli adalah Y (yaw), sumbu lock urutan alternatif adalah Z (beta), dan kontrol negatif Y sekitar 0.0865. Tabel pengukuran Godot sudah terisi dengan hasil headless di atas. Prediksi yang tertulis juga mencakup perilaku visual: kubus merah hanya memperlihatkan `pitch − roll`, kubus biru slerp mulus, lengan kembali ke pose hampir identik saat Space, dan marker kaki berubah merah → hijau saat F.

`keyboard_test.log` dari Chrome 158 headless mencatat hasil tombol dan output console:

```text
PAGE log Godot Engine v4.7.2.stable.official.ed1daf0bf - https://godotengine.org
PAGE log OpenGL API OpenGL ES 3.0 (WebGL 2.0 (OpenGL ES 3.0 Chromium)) - Compatibility - Using Device: WebKit - WebKit WebGL
PAGE log Build configuration: Emscripten 4.0.20, single-threaded, no GDExtension support.
PAGE log 3-bone FK angles = [25.0, -55.0, 70.0]
PAGE log 3-bone IK angles = (24.99999, -55.0, 70.00001)
PAGE log foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
PAGE log Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
PAGE log Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
PAGE log Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
PAGE log Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
PAGE warn [.WebGL-0x13c09506800]GL Driver Message (OpenGL, Performance, GL_CLOSE_PATH_NV, High): GPU stall due to ReadPixels
PAGE warn [.WebGL-0x13c09506800]GL Driver Message (OpenGL, Performance, GL_CLOSE_PATH_NV, High): GPU stall due to ReadPixels
PAGE warn [.WebGL-0x13c09506800]GL Driver Message (OpenGL, Performance, GL_CLOSE_PATH_NV, High): GPU stall due to ReadPixels
PAGE warn [.WebGL-0x13c09506800]GL Driver Message (OpenGL, Performance, GL_CLOSE_PATH_NV, High): GPU stall due to ReadPixels (this message will no longer repeat)
PAGE log IK pose angles = (24.99999, -55.0, 70.00001)
PAGE log FK pose angles = [25.0, -55.0, 70.0]
PAGE log foot-slide fix = true, scripted_speed = 1.0
KEYBOARD_TEST_DONE
```

Log menunjukkan `Space` mencetak `IK pose angles = (24.99999, -55.0, 70.00001)` dan `FK pose angles = [25.0, -55.0, 70.0]`, serta `F` mengubah `scripted_speed` menjadi 1.0. Build Web diuji di Chrome headless (WebGL2/SwiftShader) pada 9 Desember 2026; inspeksi visual dengan jendela browser/editor tetap merupakan langkah manual terpisah.

## 5. Kesimpulan Inspeksi

1. **Semua skrip Python berjalan bersih.** Enam perintah wajib (`fk`, `ik`, `spline`, `quaternion`, `foot_slide_bug`, `tests`) exit 0; `tests.py` melaporkan `ALL CHECKS PASSED (76 ok)`. `my_lab4.py` juga exit 0 dan meregenerasi CSV 61 sampel.
2. **Parameter sesuai laporan.** Rantai 3-bone 36/28/14 cm, sudut lokal +25/−55/+70°, ujung `(67.600, 10.213)` cm; IK target `(4,1)` menghasilkan dua solusi dengan error `~1e−16`; spline kustom 7 titik → 61 sampel; gimbal lock terbukti secara numerik; foot-slide fixed bernilai 0.
3. **Godot 4.7.2 sehat.** Headless 300 frame exit 0; FK/IK 3-bone, foot-slide, dan empat perbandingan matriks tercetak; build Web lengkap ada di `godot_project/build/web/`.
4. **Tidak ada error atau perubahan tracked yang belum di-commit.** `git diff` kosong; selain laporan ini, hanya empat file `.import` otomatis Godot yang untracked. Semua angka di laporan ini berasal dari eksekusi ulang, bukan salinan manual.

**Catatan terbuka:** NIM dan tanggal praktikum di `LAPORAN_MODUL4.md` masih placeholder; inspeksi visual dengan jendela Godot editor dan browser berjendela belum dilakukan otomatis. Keduanya tidak memengaruhi hasil eksekusi di atas.
