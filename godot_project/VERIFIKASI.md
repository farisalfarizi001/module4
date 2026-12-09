# Verifikasi Lab 3 (Godot 4)

## Yang perlu dicatat di laporan

- OS: macOS (darwin), 9 Desember 2026 (mesin penulis)
- Versi Godot: **4.7.2.stable.official.ed1daf0bf** (headless + Web export)
- Tanggal: 9 Desember 2026
- Python: `python3 --version` → 3.11.0 (di mesin penulis)

## 1. Verifikasi Python (harus hijau sebelum membuka Godot)

```bash
cd code/Module4
python3 tests.py
python3 my_lab4.py
```

Hasil yang diharapkan di mesin penulis:

- `tests.py` → `ALL CHECKS PASSED (76 ok)`
- rantai 3-bone → ujung `(67.600, 10.213)` cm
- IK dua solusi → `(-13.18°, +70.53°)` dan `(+41.25°, -70.53°)`, error FK ~1e−16
- spline sendiri → 7 control points → 61 samples
- gimbal lock di Python (double) → diff orde 1e−16; kontrol negatif Y = 0.086492
- foot-slide → gap 2.50 m menjadi 0.00 m; variasi stride → gap −1.00 m menjadi 0.00 m

## 1b. Verifikasi Godot headless (sudah dilakukan)

Perintah yang dipakai (Godot 4.7.2, macOS):

```bash
Godot --headless --path godot_project --quit-after 300
```

Exit code **0**, tanpa error. Output:

```text
3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
```

`Basis` Godot memakai float 32-bit, jadi nilai "nol" di sini adalah
**4.47e−8** (epsilon float32), bukan 1e−16 seperti Python double. Kontrol
negatif Y tetap 0.086492 — sekitar lima juta kali lebih besar, jadi Y jelas
bukan sumbu lock.

## 1c. Web export (sudah dilakukan)

Perintah (Godot 4.7.2, macOS):

```bash
Godot --headless --path godot_project --export-release "Web" build/web/index.html
```

Exit code **0**. Berkas hasil di `godot_project/build/web/`:

| File | Ukuran | Keterangan |
|---|---:|---|
| `index.html` | 5.4 KB | halaman pembungkus |
| `index.js` | 273 KB | loader |
| `index.wasm` | 38 MB | runtime Godot Web |
| `index.pck` | 20 KB | scene + data (`*.json` ikut) |

Uji serve lokal:

```bash
cd godot_project/build/web
python3 -m http.server 8765
curl -I http://127.0.0.1:8765/index.html   # 200 text/html
curl -I http://127.0.0.1:8765/index.wasm   # 200 application/wasm
```

Template export yang dipakai: `web_nothreads_release.zip` dari Godot
4.7.2 (non-threaded), dipasang di
`~/Library/Application Support/Godot/export_templates/4.7.2.stable/`.
Preset ada di `godot_project/export_presets.cfg`.

### Uji browser (Chrome headless)

Build dimuat memakai Chrome 158 headless + WebGL2/SwiftShader. Console:

```text
Godot Engine v4.7.2.stable.official.ed1daf0bf
OpenGL API OpenGL ES 3.0 (WebGL 2.0 ...)
Build configuration: Emscripten 4.0.20, single-threaded, no GDExtension support.
3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
```

Canvas 1280×800, overlay splash hilang, dan screenshot tersimpan di
`godot_project/build/screenshots/`:

- `01_spline_camera.png` — tampilan awal, kamera spline.
- `02_overview_after_C.png` — setelah tombol **C**.
- `03_arm_after_Space.png` — setelah tombol **Space** (pose IK).
- `04_foot_fix_after_F.png` — setelah tombol **F** (penanda kaki hijau).

Log keyboard: `godot_project/build/screenshots/keyboard_test.log`. Setelah
Space, console mencetak
`IK pose angles = (24.99999, -55.0, 70.00001)` dan
`FK pose angles = [25.0, -55.0, 70.0]`, jadi input keyboard benar-benar
sampai ke scene.

Ini verifikasi browser **headless**, bukan browser berjendela. Buka lewat
`http://localhost:8000` untuk pengecekan visual manual.

## 2. Buka scene Godot

1. Godot 4.2+ → Import → pilih `godot_project/project.godot` → Import & Edit.
2. Buka `scenes/Main.tscn`.
3. Tekan **F5** (Run Project). Kamera `PathCamera` harus menjadi kamera aktif.
4. Baca Output panel. Empat baris `Godot ...` harus muncul dengan angka yang
   cocok dengan prediksi di `PREDIKSI_LAB3.md`.

## 3. Kontrol

| Tombol | Efek |
|---|---|
| **Space** | Toggle lengan 3-bone: pose FK ↔ pose IK |
| **C** | Toggle kamera spline ↔ kamera overview |
| **F** | Toggle walker: buggy 1.5 m/s ↔ fixed 1.0 m/s |

## 4. Yang harus diamati

- **Lengan**: pose FK `(25°, −55°, 70°)`; setelah Space, IK menghasilkan
  sudut yang sama (target = tip FK). Output panel mencetak kedua vektor sudut.
- **Kamera**: mengikuti 7 titik kontrol hasil sampling Catmull–Rom (61 sampel),
  selalu `look_at` candi. Bandingkan dengan `data/my_camera_path_samples.csv`.
- **Gimbal**: kubus merah (Euler) terkunci pada yaw 90°; kubus biru
  (quaternion/slerp) bebas. Output panel mencetak selisih matriks.
- **Walker**: dengan bug, penanda kaki merah dan tertinggal; setelah **F**,
  penanda hijau dan tetap di bawah kaki.

## 5. Ekspor build (Lab 3 langkah 4) — sudah dilakukan

Status: **berhasil** (exit 0). Preset Web ada di `export_presets.cfg`;
template non-threaded 4.7.2 sudah terpasang. Untuk mengekspor ulang:

```bash
Godot --headless --path godot_project --export-release "Web" build/web/index.html
```

Untuk melihat build:

```bash
cd godot_project/build/web
python3 -m http.server 8000
# buka http://localhost:8000
```

Build sudah dimuat di Chrome 158 headless (WebGL2/SwiftShader): canvas
1280×800, output console cocok, dan tombol C/Space/F merespons. Yang belum:
membuka build di browser berjendela dengan mata manusia. Server lokal sudah
diuji: `index.html` merespons 200 `text/html` dan `index.wasm` 200
`application/wasm`.

## 6. Reproduksi dari bersih

```bash
# dari salinan repo yang bersih
python3 tests.py                 # harus ALL CHECKS PASSED
python3 my_lab4.py               # mencetak semua angka Lab 1-2
# buka godot_project/project.godot di Godot 4.2+

# ekspor ulang build Web (butuh template Godot 4.7.2)
Godot --headless --path godot_project --export-release "Web" build/web/index.html
```

Catat baris "Verified" di laporan: versi Godot, OS, tanggal, dan hasil
`tests.py`.

## 7. Batasan yang jujur

- Godot sudah dijalankan **headless** (300 frame, exit 0), outputnya cocok
  dengan prediksi, build Web sudah diekspor (exit 0), dan build dimuat di
  Chrome headless (canvas 1280×800, tombol C/Space/F merespons). Yang belum
  dilakukan adalah inspeksi dengan mata di editor berjendela dan browser
  berjendela; jalankan langkah 2–5 untuk itu.
- Aset Godot adalah primitive mesh (`CapsuleMesh`, `BoxMesh`, `SphereMesh`)
  dan candi prosedural; tidak ada aset eksternal. Jika Anda mengimpor
  Mixamo/Sketchfab, catat sumber dan lisensinya.
- Rantai 3-bone di Godot adalah rancangan, bukan hasil ukur lampu nyata.
  Ganti angka di `fk.py`, `tests.py`, `my_lab4.py`, dan
  `godot_project/scripts/arm_kinematics.gd` jika Anda mengukur objek sendiri.
