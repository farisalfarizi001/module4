# Prediksi Lab 3 — sebelum scene diuji

Tulisan ini adalah **prediksi tertulis sebelum menjalankan scene**, sesuai
Lab 3 langkah 3. Isi angka pengukuran setelah Anda menjalankan Godot di tabel
paling bawah.

## Rig/rantai yang dipakai

Rantai 3-bone "lampu meja artikulasi" **rancangan** yang sama dengan Lab 1–2
(bukan hasil ukur objek fisik):

| Link | Panjang (cm) | Sudut lokal | Sudut global |
|---|---:|---:|---:|
| 1 (pangkal → siku) | 36.0 | +25° | +25° |
| 2 (siku → pergelangan) | 28.0 | −55° | −30° |
| 3 (pergelangan → kepala lampu) | 14.0 | +70° | +40° |

Di Godot, skala 1 unit = 10 cm, jadi panjang yang dipakai adalah 3.6, 2.8,
1.4 unit. Titik ujung FK = (6.760, 1.021, 0) relatif terhadap pangkal.

## Prediksi gimbal lock — urutan asli `R = Rz(roll) Ry(yaw) Rx(pitch)`

Sumbu tengah adalah **Y (yaw)**. Pada `yaw = 90°`, rotasi pitch (X) dan roll
(Z) berakhir mengelilingi sumbu world yang sama; hanya `pitch − roll` yang
teramati.

Prediksi numerik sebelum diukur:

| Pasangan (pitch, yaw, roll) | `pitch − roll` | Prediksi `max|M1 − M2|` |
|---|---:|---:|
| (20°, 90°, 10°) vs (15°, 90°, 5°) | 10° | ≈ 0 (orde 1e−16) |
| (20°, 90°, 10°) vs (10°, 90°, 0°) | 10° | ≈ 0 (orde 1e−17) |

Prediksi untuk kubus quaternion: slerp antara dua orientasi tidak memiliki
konfigurasi singular; kubus harus mencapai orientasi antara dengan mulus.
Tidak ada pasangan sudut yang "kehilangan" satu DOF.

## Prediksi urutan alternatif `R = Rx(alpha) Rz(beta) Ry(gamma)`

Sumbu tengah adalah **Z (beta)**. Pada `beta = 90°`, hanya `alpha − gamma`
yang teramati. Prediksi:

| Kasus | Prediksi `max|M1 − M2|` |
|---|---:|
| `beta = 90°`, (20,90,10) vs (15,90,5) | ≈ 0 |
| `beta = 90°`, (20,90,10) vs (10,90,0) | ≈ 0 |
| Kontrol negatif `gamma = 90°` (Y), (20,10,90) vs (15,5,90) | **≠ 0**, sekitar 0.0865 |

Jadi untuk urutan ini sumbu yang terkunci adalah **Z**, bukan Y (yaw).

## Jebakan penting di Godot

`Node3D.rotation` di Godot memakai urutan Euler default **YXZ**, bukan
`Rz Ry Rx`. Kalau kode menulis `rotation = Vector3(pitch, yaw, roll)` tanpa
mengubah `rotation_order`, yang terkunci justru **pitch**, bukan yaw. Karena
itu `gimbal_lock_demo.gd` membangun `Basis` secara eksplisit:

```gdscript
Basis(Vector3(0, 0, 1), deg_to_rad(roll))
* Basis(Vector3(0, 1, 0), deg_to_rad(yaw))
* Basis(Vector3(1, 0, 0), deg_to_rad(pitch))
```

Ini memaksa urutan yang sama dengan `quaternion.py`.

## Tabel pengukuran setelah menjalankan Godot

Di skrip sudah ada `print()` untuk keempat nilai ini. Hasil di bawah dicetak
oleh Godot 4.7.2 headless pada macOS (lihat `VERIFIKASI.md`).

| Pemeriksaan | Prediksi Python (double) | Hasil Godot (float32) |
|---|---:|---:|
| RzRyRx yaw=90, pasangan 1 | 1.11e−16 | 4.47e−8 |
| RzRyRx yaw=90, pasangan 2 | 1.06e−17 | 2.98e−8 |
| RxRzRy beta=90, pasangan 1 | 1.11e−16 | 4.47e−8 |
| RxRzRy gamma=90 (kontrol negatif) | 0.086492 | 0.0864924 |

Catatan penting: `Basis` Godot memakai float 32-bit, jadi "nol" di Godot
berarti **orde 1e−8** (epsilon float32), bukan 1e−16 seperti Python double.
Yang penting adalah perbandingan relatif: pasangan lock ~4e−8, kontrol negatif
0.0865 — selisih lima juta kali lipat. Ini tetap bukti bahwa sumbu Y tidak
terkunci untuk urutan alternatif.

## Yang harus terlihat di scene

- Kubus merah (Euler) berputar tetapi hanya memperlihatkan perubahan
  `pitch − roll`; pada `yaw = 90°` ia tidak bisa mencapai orientasi yang
  membedakan pitch dan roll secara independen.
- Kubus biru (quaternion/slerp) berputar mulus dan mencapai orientasi antara.
- Lengan 3-bone menampilkan pose FK (25°, −55°, 70°); tekan **Space** untuk
  mode IK. Karena target IK sama dengan tip FK, lengan harus kembali ke pose
  yang hampir identik — ini cross-check IK→FK.
- Walker: tekan **F** untuk berpindah dari kecepatan buggy 1.5 m/s ke
  kecepatan benar `stride_per_cycle × cycle_rate = 1.0 m/s`; penanda kaki
  berubah dari merah (gap > 5 cm) menjadi hijau.

## Status build

Web build berhasil diekspor 9 Desember 2026 ke
`godot_project/build/web/index.html` dengan Godot 4.7.2 (Web, non-threaded)
dan dimuat di Chrome 158 headless (WebGL2/SwiftShader). Canvas 1280×800,
output console cocok, tombol C/Space/F merespons (Space mencetak IK/FK pose
angles); screenshot dan `keyboard_test.log` di
`godot_project/build/screenshots/`. Inspeksi dengan mata di browser
berjendela masih perlu dilakukan.
