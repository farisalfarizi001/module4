# Panduan Menjalankan Project — Modul 4 Grafika Komputer

Panduan ini menjelaskan cara menjalankan seluruh bagian project: skrip Python,
scene Godot, build Web, dan dashboard output. Ditulis untuk macOS, tetapi
bagian Python dan Web build juga berlaku di Linux/Windows dengan penyesuaian
perintah.

**Toolchain yang dipakai saat project ini diverifikasi:**

| Komponen | Versi |
|---|---|
| Python | 3.11.0 (3.10+ cukup) |
| Godot | 4.7.2.stable |
| Browser | Chrome 158 (disarankan Chrome/Edge) |
| OS | macOS |

---

## 1. Ringkasan cepat

| Yang ingin dijalankan | Perintah singkat | URL / hasil |
|---|---|---|
| Tes Python | `python3 tests.py` | `ALL CHECKS PASSED (76 ok)` |
| Skrip Python | `python3 fk.py`, `ik.py`, dst. | Output di terminal |
| Godot editor | Buka `godot_project/project.godot`, tekan **F5** | Scene 3D |
| Build Web | `python3 -m http.server 8000` dari root | `http://localhost:8000/godot_project/build/web/index.html` |
| Dashboard | Double-click `Buka Dashboard.command` | `http://localhost:8000/dashboard.html` |
| Dashboard manual | `python3 -m http.server 8000` dari root | `http://localhost:8000/dashboard.html` |

> **Penting:** build Web Godot **tidak bisa** dibuka dengan double-click
> `index.html` (`file://`). Harus lewat server HTTP lokal.

---

## 2. Prasyarat

### 2.1 Cek Python

```bash
python3 --version
```

Project memakai standard library untuk kode inti, jadi tidak perlu
`pip install` untuk menjalankan `fk.py`, `ik.py`, `spline.py`,
`quaternion.py`, `foot_slide_bug.py`, atau `tests.py`.

`pypdf` hanya dibutuhkan kalau kamu mau **membuat ulang dashboard**
(`make_dashboard.py`):

```bash
python3 -m pip install --user pypdf
```

### 2.2 Cek Godot

Godot yang dipakai saat verifikasi ada di:

```bash
"$HOME/Applications/Godot-4.7.2.app/Contents/MacOS/Godot" --version
```

Kalau lokasinya berbeda, sesuaikan path-nya. Project ini ditulis untuk
Godot 4.7.2; versi 4.2+ mungkin bisa membuka scene, tetapi belum tentu
identik.

### 2.3 Browser

Gunakan **Chrome** atau **Edge** untuk build Web. Safari bisa dipakai, tetapi
WebGL/WebAssembly dan input keyboard kadang berbeda.

---

## 3. Struktur folder yang penting

```text
Module4/
├── fk.py                     # forward kinematics
├── ik.py                     # inverse kinematics
├── spline.py                 # Catmull-Rom
├── quaternion.py             # slerp + gimbal lock
├── foot_slide_bug.py         # diagnosis foot-slide
├── tests.py                  # 76 pemeriksaan
├── my_lab4.py                # bukti Lab 1-2 + CSV
├── data/                     # JSON & CSV pendukung
├── dashboard.html            # dashboard output (butuh HTTP)
├── make_dashboard.py         # regenerate dashboard
├── Buka Dashboard.command    # launcher macOS
├── LAPORAN_MODUL4.pdf        # laporan 12 halaman
├── File Lampiran.pdf         # lampiran dashboard 8 halaman
├── dist/                     # ZIP distribusi (di-ignore Git)
└── godot_project/
    ├── project.godot
    ├── scenes/Main.tscn
    ├── scripts/*.gd
    ├── data/*.json
    └── build/
        ├── web/              # build Web (di-ignore Git)
        └── screenshots/      # 4 screenshot + keyboard_test.log
```

---

## 4. Menjalankan skrip Python

Semua perintah dijalankan dari **root folder project** (folder yang berisi
`fk.py` dan `tests.py`).

```bash
cd "/Users/hersanda/SEMESTER 5/GRAFIKA KOMPUTER/Module4"
```

### 4.1 Jalankan semua tes

```bash
python3 tests.py
```

Output akhir yang diharapkan:

```text
ALL CHECKS PASSED (76 ok)
```

### 4.2 Jalankan skrip satu per satu

```bash
python3 fk.py
python3 ik.py
python3 spline.py
python3 quaternion.py
python3 foot_slide_bug.py
```

Contoh output `fk.py`:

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

### 4.3 Jalankan bukti Lab 1-2

```bash
python3 my_lab4.py
```

Perintah ini mencetak semua angka Lab 1-2 dan **menulis ulang**
`data/my_camera_path_samples.csv` (61 sampel + header). Output akhirnya:

```text
Done. Then run: python tests.py
```

Kalau kamu hanya ingin melihat output tanpa mengubah CSV, jangan jalankan
`my_lab4.py`; gunakan output yang sudah tersimpan di
`data/my_lab4_output.txt`.

---

## 5. Menjalankan scene di Godot editor

### 5.1 Buka project

Cara 1 — lewat aplikasi:

```bash
open "$HOME/Applications/Godot-4.7.2.app"
```

Cara 2 — langsung dari Terminal:

```bash
"$HOME/Applications/Godot-4.7.2.app/Contents/MacOS/Godot" --path godot_project
```

Di Godot Project Manager:

1. Klik **Import**.
2. Pilih `godot_project/project.godot`.
3. Klik **Import & Edit**.
4. Tunggu proses import selesai (pertama kali bisa agak lama).

### 5.2 Buka scene dan jalankan

1. Di panel **FileSystem**, buka `scenes/Main.tscn`.
2. Tekan **F5** (di Mac bisa **Fn+F5**) atau klik tombol **Run Project**.
3. Fokuskan jendela game sebelum menekan tombol keyboard.

### 5.3 Kontrol

| Tombol | Fungsi |
|---|---|
| **Space** | Toggle lengan 3-bone: pose FK ↔ pose IK |
| **C** | Toggle kamera spline ↔ kamera overview |
| **F** | Toggle walker: buggy 1.5 m/s ↔ fixed 1.0 m/s |

### 5.4 Output yang diharapkan

Di panel **Output** Godot, kurang lebih muncul:

```text
3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
```

Kalau ingin cek headless tanpa membuka jendela:

```bash
"$HOME/Applications/Godot-4.7.2.app/Contents/MacOS/Godot" \
  --headless --path godot_project --quit-after 300
```

Exit code harus `0` dan output di atas harus muncul.

---

## 6. Menjalankan build Web Godot

Build Web ada di:

```text
godot_project/build/web/index.html
```

Folder ini **di-ignore Git**, jadi kalau kamu melakukan clone bersih dan
folder `build/web/` tidak ada, lihat bagian 6.4.

### 6.1 Serve dari root project

Dari root `Module4`:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Buka:

```text
http://localhost:8000/godot_project/build/web/index.html
```

### 6.2 Serve dari folder build

Cara ini membuat URL lebih pendek:

```bash
cd godot_project/build/web
python3 -m http.server 8000 --bind 127.0.0.1
```

Buka:

```text
http://localhost:8000
```

### 6.3 Cara memakai scene

1. Tunggu `index.wasm` (sekitar 38 MB) selesai dimuat.
2. Klik canvas dulu agar keyboard fokus.
3. Gunakan kontrol yang sama: **Space**, **C**, **F**.

Kalau build berhasil dimuat, console browser menampilkan output Godot yang
sama dengan headless, misalnya:

```text
3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
```

### 6.4 Kalau `build/web/` tidak ada

Pilihan pertama: pakai ZIP build Web yang tersedia:

```text
dist/Module4_Hersanda_web_build.zip
```

Ekstrak, lalu serve folder hasil ekstrak:

```bash
cd Module4_Hersanda_web
python3 -m http.server 8000
```

Pilihan kedua: ekspor ulang dari Godot. Ini membutuhkan **export template
Godot 4.7.2** yang sudah terpasang:

```bash
"$HOME/Applications/Godot-4.7.2.app/Contents/MacOS/Godot" \
  --headless --path godot_project \
  --export-release "Web" build/web/index.html
```

Hasilnya muncul di `godot_project/build/web/`.

### 6.5 Jangan lakukan ini

```text
❌ Double-click godot_project/build/web/index.html
❌ Buka lewat file:///Users/...
```

Build Godot Web membutuhkan HTTP agar WebAssembly dan file `.pck` bisa
dimuat. Kalau dibuka lewat `file://`, halaman biasanya blank atau gagal
dengan error CORS.

### 6.6 Menghentikan server

Tekan **Ctrl+C** di Terminal tempat server berjalan.

Kalau server berjalan di background dan kamu lupa PID-nya:

```bash
lsof -nP -iTCP:8000 -sTCP:LISTEN
kill <PID>
```

---

## 7. Menjalankan dashboard

Dashboard menampilkan output Python, output Godot, screenshot, laporan PDF,
dan tombol build Web.

### 7.1 Cara sekali-klik (macOS)

1. Buka folder project di Finder.
2. Double-click **`Buka Dashboard.command`**.
3. Kalau macOS menolak, klik kanan → **Open**.
4. Biarkan jendela Terminal tetap terbuka.
5. Browser akan terbuka ke:

```text
http://localhost:8000/dashboard.html
```

Kalau file tidak bisa dieksekusi:

```bash
chmod +x "Buka Dashboard.command"
```

### 7.2 Cara manual

Dari root project:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Buka:

```text
http://localhost:8000/dashboard.html
```

### 7.3 Yang bisa dilakukan di dashboard

- Lihat ringkasan hasil tes dan jumlah halaman laporan.
- Buka output lengkap tiap skrip Python.
- Lihat output Godot headless.
- Lihat 4 screenshot build Web.
- Buka `LAPORAN_MODUL4.pdf` di tab baru kalau iframe PDF kosong.
- Klik **Buka build Web →** untuk membuka scene interaktif.

### 7.4 Kalau port 8000 sudah dipakai

Cek prosesnya:

```bash
lsof -nP -iTCP:8000 -sTCP:LISTEN
```

Matikan process yang mengganggu:

```bash
kill <PID>
```

Atau jalankan dashboard di port lain:

```bash
PORT=8001 "./Buka Dashboard.command"
```

Manual:

```bash
python3 -m http.server 8001 --bind 127.0.0.1
```

Lalu buka:

```text
http://localhost:8001/dashboard.html
```

---

## 8. Regenerate dashboard (opsional)

Jalankan ini hanya kalau kamu mengubah skrip, laporan, atau ingin dashboard
menampilkan output terbaru.

```bash
python3 -m pip install --user pypdf   # kalau belum ada
python3 make_dashboard.py
```

Apa yang dilakukan skrip ini:

1. Menjalankan `tests.py`, `my_lab4.py`, dan lima skrip Python lain.
2. Menjalankan Godot headless 300 frame.
3. Membaca jumlah halaman `LAPORAN_MODUL4.pdf`.
4. Menulis ulang `dashboard.html` dan `data/my_camera_path_samples.csv`.

Kalau Godot tidak ada di path default:

```bash
GODOT_BIN="/path/ke/Godot" python3 make_dashboard.py
```

Catatan: `make_dashboard.py` membutuhkan `pypdf`. Kalau muncul
`ModuleNotFoundError: No module named 'pypdf'`, install dulu seperti di atas.

---

## 9. Ekspektasi hasil verifikasi

Setelah semuanya berjalan, minimal ini yang harus terpenuhi:

- [ ] `python3 tests.py` → `ALL CHECKS PASSED (76 ok)`
- [ ] `python3 fk.py` → ujung rantai lampu `(67.600, 10.213)` cm
- [ ] `python3 ik.py` → dua solusi, error FK sekitar `1e-16`
- [ ] `python3 spline.py` → 7 titik kontrol → 61 sampel
- [ ] `python3 quaternion.py` → slerp dan gimbal lock sesuai output
- [ ] `python3 foot_slide_bug.py` → gap buggy `2.50 m`, fixed `0.00 m`
- [ ] Godot headless → exit `0`, output numerik muncul
- [ ] Build Web → canvas tampil, tombol **C/Space/F** merespons
- [ ] Dashboard → `http://localhost:8000/dashboard.html` terbuka
- [ ] `LAPORAN_MODUL4.pdf` → 12 halaman
- [ ] `File Lampiran.pdf` → 8 halaman

---

## 10. Troubleshooting

| Gejala | Kemungkinan penyebab | Solusi |
|---|---|---|
| `python3: command not found` | Python belum terpasang / tidak di PATH | Install Python 3.10+, atau coba `python` |
| `ModuleNotFoundError: pypdf` | `pypdf` belum terpasang | `python3 -m pip install --user pypdf` |
| `Address already in use` | Port 8000 dipakai proses lain | `lsof -nP -iTCP:8000 -sTCP:LISTEN`, lalu `kill <PID>` atau pakai port lain |
| Dashboard 404 | Server dijalankan dari folder yang salah | Jalankan dari root `Module4`, bukan dari `godot_project/` |
| Build Web blank | Dibuka lewat `file://` | Serve lewat `python3 -m http.server`, buka `http://localhost:8000/...` |
| Build Web stuck di loading | `index.wasm` belum termuat / server salah | Cek Network tab, pastikan wasm 200, tunggu 38 MB selesai |
| Keyboard tidak merespons | Canvas belum fokus | Klik canvas dulu, baru tekan Space/C/F |
| PDF tidak muncul di dashboard | Browser memblokir iframe PDF | Klik **Buka PDF di tab baru** |
| `Buka Dashboard.command` tidak bisa dibuka | Gatekeeper / permission | Klik kanan → Open, atau `chmod +x` |
| Godot command not found | Path aplikasi berbeda | Sesuaikan path atau set `GODOT_BIN` |
| Scene Godot kosong | Belum membuka `Main.tscn` / belum Run | Buka `scenes/Main.tscn`, tekan F5 |
| `build/web/` tidak ada | Folder di-ignore Git | Pakai ZIP build Web atau ekspor ulang |
| `dist/` tidak ada | Folder di-ignore Git | Minta/ambil ZIP distribusi dari folder submission |

---

## 11. Catatan penting

1. **Build Web dan `dist/` di-ignore Git.** Kalau clone repo di mesin lain,
   folder `godot_project/build/web/` dan `dist/` tidak ikut. Gunakan ZIP
   distribusi atau ekspor ulang.
2. **`File Lampiran.pdf` ada di root project.** File ini adalah render
   dashboard 8 halaman. Kalau kamu membuat ZIP distribusi baru, pastikan file
   ini ikut dimasukkan.
3. **`LAPORAN_MODUL4.md` masih punya placeholder NIM dan tanggal praktikum.**
   Isi dulu sebelum submit, lalu generate ulang PDF-nya.
4. **Dashboard adalah snapshot.** Kalau kode berubah, jalankan
   `python3 make_dashboard.py` supaya angka dan commit di dashboard ikut
   diperbarui.
5. **Jangan commit folder build Web 38 MB** kecuali memang diperlukan.
   Repo saat ini mengandalkan ZIP terpisah untuk build Web.

---

## 12. Urutan yang paling aman untuk demo

```bash
# 1. Masuk ke folder project
cd "/Users/hersanda/SEMESTER 5/GRAFIKA KOMPUTER/Module4"

# 2. Pastikan Python hijau
python3 tests.py

# 3. Jalankan dashboard + build Web
python3 -m http.server 8000 --bind 127.0.0.1
```

Lalu buka:

```text
http://localhost:8000/dashboard.html
```

Klik **Buka build Web →**, tunggu loading, klik canvas, dan coba:

```text
Space  -> FK/IK lengan
C      -> kamera spline/overview
F      -> foot-slide buggy/fixed
```

Untuk demo Godot editor, buka `godot_project/project.godot` dan tekan **F5**.
