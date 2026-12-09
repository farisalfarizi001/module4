# Laporan Praktikum Grafika Komputer — Modul 4
## Animasi, Kinematika & Game Engine

**Nama:** Hersanda  
**NIM:** ................................  
**Kelas:** S1 Informatika — Semester 5  
**Mata kuliah:** Grafika Komputer (`25MP7716G030`)  
**Tanggal praktikum:** ................................  
**Toolchain:** macOS (darwin), Python 3.11.0, Godot 4.7.2.stable (headless + Web export, 9 Desember 2026)

> **Status rantai:** rantai 3-bone dalam laporan ini adalah **rantai rancangan
> (designed chain)**, bukan hasil pengukuran lampu fisik. Modul memberi opsi
> "ukur atau rancang", dan laporan ini memilih **rancang** dengan ukuran
> 36/28/14 cm yang proporsional untuk lampu meja. Tidak ada klaim bahwa angka
> ini berasal dari objek nyata. Semua angka di bawah dihasilkan oleh kode di
> folder ini dan dapat direproduksi dengan perintah di bagian akhir.

---

## 0. Ringkasan artefak

| Artefak | Berkas | Isi |
|---|---|---|
| Rantai 3-bone sendiri | `fk.py` (`MY_CHAIN_CM`) | lampu meja artikulasi **rancangan** 36/28/14 cm, sudut lokal +25°/−55°/+70° |
| IK dua solusi | `ik.py` | aturan cosinus, elbow-up dan elbow-down, verifikasi FK |
| Spline sendiri | `spline.py`, `data/my_camera_path.json` | 7 titik kontrol, 61 sampel Catmull–Rom |
| Quaternion & gimbal lock | `quaternion.py` | slerp, urutan `RzRyRx`, urutan alternatif `RxRzRy`, drift norm |
| Diagnosis foot-slide | `foot_slide_bug.py` | bug 1.5 m/s vs 1.0 m/s, perbaikan, stride berubah |
| Bukti Lab 1–2 | `my_lab4.py` | mencetak semua angka dan menulis CSV sampel |
| Output lengkap | `data/my_lab4_output.txt` | keluaran `my_lab4.py` tanggal 9 Desember 2026 |
| Tes | `tests.py` | 76 pemeriksaan, termasuk 36 tambahan Lab 1–2 |
| Scene Godot | `godot_project/` | lengan 3-bone, kamera spline 7 titik, walker, gimbal, candi |
| Build Web | `godot_project/build/web/` | HTML5 build Godot 4.7.2 + screenshot di `build/screenshots/` |
| Prediksi Lab 3 | `godot_project/PREDIKSI_LAB3.md` | prediksi tertulis sebelum scene diuji |
| Verifikasi Godot | `godot_project/VERIFIKASI.md` | langkah buka scene, kontrol, ekspor |

---

## 1. Lab 1 — Rantai kinematik sendiri dan forward kinematics

### 1.1 Objek yang dipilih

Objek: **lampu meja artikulasi 3-bone** (pangkal → siku → pergelangan →
kepala lampu).

**Status: rantai rancangan (designed chain), bukan hasil pengukuran objek
fisik.** Modul memberi dua opsi, "ukur atau rancang"; saya memilih **rancang**
karena tidak ada lampu artikulasi yang bisa diukur saat pengerjaan. Panjang
36/28/14 cm dipilih agar total jangkauan 78 cm, proporsional untuk lampu meja
dan cukup untuk memperlihatkan tekukan siku serta kepala lampu. Tidak ada
klaim bahwa dimensi ini berasal dari lampu nyata.

Jika ingin memakai ukuran objek nyata, ubah tiga panjang dan sudut lokal di
`fk.py`, lalu sesuaikan angka harapan di `tests.py`, `my_lab4.py`, dan skrip
Godot `arm_kinematics.gd`.

| Link | Panjang | Sudut lokal | Sudut global |
|---|---:|---:|---:|
| 1 — pangkal ke siku | 36.0 cm | +25° | +25° |
| 2 — siku ke pergelangan | 28.0 cm | −55° | −30° |
| 3 — pergelangan ke kepala lampu | 14.0 cm | +70° | +40° |

Sudut lokal adalah sudut link terhadap **arah link induknya**, bukan terhadap
sumbu X dunia. Sudut global adalah jumlah kumulatif sudut lokal dari root:

\[
\theta_i^{\text{global}} = \sum_{k=1}^{i} \theta_k^{\text{local}},
\qquad
j_i = j_{i-1} + \ell_i(\cos\theta_i^{\text{global}}, \sin\theta_i^{\text{global}}).
\]

### 1.2 Hitungan tangan

Gunakan derajat untuk cos/sin (kalkulator dalam mode DEG), lalu jumlahkan
komponen vektor:

| Link | \(\theta\) global | \(\Delta x = \ell\cos\theta\) | \(\Delta y = \ell\sin\theta\) | Ujung joint |
|---|---:|---:|---:|---:|
| 1 | 25° | \(36\cos25° = 32.627\) | \(36\sin25° = 15.214\) | (32.627, 15.214) |
| 2 | −30° | \(28\cos(-30°) = 24.249\) | \(28\sin(-30°) = -14.000\) | (56.876, 1.214) |
| 3 | 40° | \(14\cos40° = 10.725\) | \(14\sin40° = 8.999\) | **(67.600, 10.213)** |

Jadi ujung lampu ada di **(67.600, 10.213) cm**. `fk.py` memberikan angka yang
sama:

```text
base   = (  0.000,   0.000)
elbow  = ( 32.627,  15.214)   global angle =  25.0 deg
wrist  = ( 56.876,   1.214)   global angle = -30.0 deg
tip    = ( 67.600,  10.213)   global angle =  40.0 deg
```

Kesalahan terhadap hitungan tangan: **0.00e+00 cm** (pada presisi cetak).

### 1.3 Mengapa rig menyimpan transformasi lokal, bukan global?

Karena setiap bone adalah anak dari bone induknya. Jika induk digeser atau
dirotasi, semua anak otomatis ikut karena transformasi world anak adalah

\[
M_{\text{world, anak}} = M_{\text{world, induk}} \cdot M_{\text{lokal, anak}}.
\]

Kalau yang disimpan adalah transformasi global, memindahkan satu induk
memaksa kita menghitung ulang semua global anaknya, dan pose hasil animasi
menjadi sulit dipakai ulang. Animator juga meng-keyframe hal yang intuitif:
"tekuk siku 60°", bukan "arahkan lengan bawah ke 90° di world space". Inilah
alasan `fk.py` memakai `local_angle_deg` dan menjumlahkannya dari root ke leaf.

### 1.4 Refleksi: apa yang ditangani `Skeleton3D`/`SkeletonIK3D` yang tidak ditangani `fk.py`?

`fk.py` sengaja hanya memodelkan **rantai planar 2D**: daftar
`(length, local_angle_deg)` tanpa orientasi 3D, tanpa batas joint, tanpa
skinning, tanpa cabang, dan tanpa solver untuk rantai lebih dari dua bone.
Model itu cukup untuk membuktikan rumus FK dengan tangan, tetapi tidak cukup
untuk karakter atau kamera 3D yang sebenarnya.

Godot `Skeleton3D` menangani **hierarki bone 3D** beserta dua pose yang
berbeda: *rest pose* (transform awal bone) dan *pose* (transform yang sedang
dianimasikan). Keduanya disimpan sebagai transform lokal relatif terhadap
induk; engine yang menghitung *global pose* relatif terhadap skeleton,
kemudian mengikat mesh ke bone lewat *skin*. `Skeleton3D` juga memisahkan
rotasi bone sebagai `Quaternion` dan menyediakan API untuk pose position,
rotation, scale per bone, sehingga animasi, skinning, dan ragdoll bisa
memakai hierarki yang sama. `fk.py` tidak punya semua itu: ia hanya
menjumlahkan sudut dan melangkah sepanjang arah global.

`SkeletonIK3D` (di Godot 4.7 ditandai *deprecated* dan digantikan arah
`SkeletonModifier3D`, tetapi dokumentasinya masih menjadi acuan) memakai
**FABRIK** secara internal untuk memutar seluruh bone dalam rantai agar ujung
bone mencapai target 3D. Ia punya `target`, `root_bone`, `tip_bone`,
`max_iterations`, `min_distance`, `magnet` (pole target), dan `influence`
untuk mencampur hasil IK dengan animasi. `ik.py` hanya menyelesaikan dua bone
planar secara closed-form: tidak ada target 3D, tidak ada pole target, tidak
ada joint limit, dan tidak ada percabangan. Perbedaan ini penting: solver
iteratif bisa menangani rantai panjang dan batasan, tetapi hasilnya tidak
tunggal dan perlu diatur; closed-form 2-bone justru memberi solusi eksak yang
bisa diverifikasi dengan tangan.

Alasan pembagian ini: `fk.py`/`ik.py` adalah **model matematis yang
transparan** untuk belajar dan untuk menjadi *oracle* pengujian; engine adalah
**runtime** yang mengurus performa, integrasi animasi, skinning, dan
kamera. Godot memakai quaternion untuk orientasi bone, sedangkan kita tetap
menulis Euler di inspector karena Euler lebih mudah dibaca manusia — engine
yang mengonversi dan menjaga stabilitasnya.

Sumber: Godot 4.7 documentation, `Skeleton3D` dan `SkeletonIK3D`
(https://docs.godotengine.org/en/stable/classes/class_skeleton3d.html dan
`.../class_skeletonik3d.html`), diakses 9 Desember 2026.

### 1.5 Akurasi punya taruhan

**(a) Gimbal lock pada rantai sendiri.** Rantai lampu di Lab 1 adalah rantai
**planar** dengan satu sumbu rotasi, jadi secara fisik ia tidak bisa mengalami
gimbal lock 3D. Yang dimaksud modul adalah orientasi **rig 3D** yang memakai
rantai itu sebagai lengan. Pada urutan yang dipakai `quaternion.py`,
\(R=R_z(\text{roll})R_y(\text{yaw})R_x(\text{pitch})\), sumbu tengah adalah
**Y (yaw)**. Saat yaw = 90°, \(R_y(90°)\) mengirim sumbu X ke −Z. Rotasi
pitch tentang X dan rotasi roll tentang Z lalu menjadi rotasi tentang sumbu
world yang sama; hanya kombinasi **pitch − roll** yang teramati. Pada urutan
alternatif \(R_x(\alpha)R_z(\beta)R_y(\gamma)\), sumbu tengah adalah **Z
(beta)**; saat beta = 90°, hanya **alpha − gamma** yang teramati. Jadi sumbu
yang terkunci bergantung pada urutan komposisi, bukan pada nama “pitch”.

**(b) Insiden Apollo 11 (Juli 1969).** Platform inersia Apollo memakai tiga
gimbal. Ketika gimbal tengah mendekati 90°, dua sumbu menjadi sejajar dan satu
derajat kebebasan hilang. Kru tidak bisa “berotasi sedikit lagi” karena di
dekat lock, kecepatan sudut yang dibutuhkan gimbal luar menuju tak hingga;
inersia, gesekan, dan batas motor membuatnya tidak mungkin. Solusi yang
dipakai: peringatan “gimbal lock” pada 70°, platform **dibekukan pada 85°**,
lalu kru mengubah attitude pesawat dan melakukan realignment manual dengan
bintang. Insinyur Apollo **menolak gimbal keempat** demi kesederhanaan,
ukuran, dan keandalan; Michael Collins bercanda meminta “fourth gimbal for
Christmas” setelah mendarat. Ini keputusan desain yang diambil: bukan menambah
gimbal, tetapi prosedur peringatan + freeze + realignment. (Mindell, *Digital
Apollo*, MIT Press, 2008; Collins, *Carrying the Fire*, 1974; NASA Apollo
Lunar Surface Journal, Hoag 1963 dan Jones & Fjeld 2006.)

**(c) Foot-sliding pada peluncuran *Cyberpunk 2077*.** Game ini dirilis
10 Desember 2020 dan menjadi contoh publik glitch animasi-karakter/penempatan
kaki; CD Projekt Red menyampaikan permintaan maaf publik pada 13 Januari 2021
setelah kritik luas atas keadaan peluncuran. Secara teknis, foot-sliding
terjadi ketika jarak yang ditempuh root tidak sama dengan jarak yang
“dienkodekan” animasi: \(d_\text{root}(t)=v_s t\) sedangkan
\(d_\text{animasi}(t)=S f t\), sehingga
\(\text{gap}(t)=(v_s-Sf)t\). Keputusan desain yang diadopsi studio modern:
mengekstrak **root motion** dari klip atau menyamakan kecepatan root dengan
`stride_per_cycle × cycle_rate`, lalu menambahkan pengecekan sinkronisasi.
(Polygon, “CD Projekt: 'Don't fault devs' for Cyberpunk 2077's launch”,
13 Januari 2021; tanggal rilis 10 Desember 2020.)

**(d) Pengecekan otomatis yang bisa dijalankan sebelum peluncuran.**

1. **Gimbal lock:** uji matriks untuk urutan yang dipakai pada
   \((20°,90°,10°)\) vs \((15°,90°,5°)\); assert `max|M1−M2| < 1e−6`
   (double) dan bandingkan dengan kontrol negatif yang harus jauh lebih
   besar. Tambahkan peringatan runtime bila sudut gimbal tengah melewati
   ambang, misalnya \(|\text{yaw}|>85°\).
2. **Foot-sliding:** hitung
   `gap(t) = root_distance(t) − animation_distance(t)` pada setiap sampel;
   assert `|gap(t)| < 1e−6` setelah perbaikan, dan gagalkan build bila
   kecepatan root tidak sama dengan `stride_per_cycle × cycle_rate`.
3. **IK tidak terjangkau:** cek \(d \in [|l_1-l_2|, l_1+l_2]\) sebelum
   memanggil `acos`; lempar `UnreachableTarget`, jangan meng-clamp diam-diam.
   Ini menjaga agar pose yang mustahil tidak “terlihat masuk akal” tetapi
   salah.

---

## 2. Lab 2 — Primitif from-scratch dan diagnosis bug

### 2.1 Reproduksi E1–E4

| Contoh | Hasil yang diharapkan | Hasil kode |
|---|---|---|
| E1 FK | elbow (2.598, 1.500), hand (2.598, 3.500); sudut global 30°, 90° | cocok |
| E2 IK | \(\theta_1=-13.18°\), \(\theta_2=70.53°\); FK kembali ke (4, 1) | error \(4.44\times10^{-16}\) |
| E3 spline | \(q(0.5)=(3.0, 1.0)\) pada segmen P1→P2 | cocok |
| E4 slerp | \((0.9511, 0, 0.3090, 0)\), yaitu rotasi 36° tentang +Y | cocok; sudut 36.00° |

### 2.2 Rantai 3-bone sendiri dan cross-check

Rantai yang sama dengan Lab 1 dipakai sebagai `MY_CHAIN_CM` di `fk.py`.
`python fk.py` mencetak pose 3-bone; `python my_lab4.py` mencetak rincian
hitungan tangan. Inilah cross-check yang diminta Lab 2 item 1: hitung satu
pose dengan tangan, lalu cocokkan dengan `fk.py`.

### 2.3 IK analitik: aturan cosinus dan dua solusi

Untuk target \(t=(t_x,t_y)\), jarak \(d=\|t\|\). Segitiga bahu–siku–target
mempunyai sisi \(\ell_1,\ell_2,d\). Sudut dalam di siku adalah
\(\pi-\theta_2\), sehingga aturan cosinus memberi

\[
d^2 = \ell_1^2+\ell_2^2-2\ell_1\ell_2\cos(\pi-\theta_2)
     = \ell_1^2+\ell_2^2+2\ell_1\ell_2\cos\theta_2,
\]

\[
\boxed{\cos\theta_2 = \frac{d^2-\ell_1^2-\ell_2^2}{2\ell_1\ell_2}}.
\]

Sudut bahu adalah arah ke target dikurangi koreksi tekukan siku:

\[
\theta_1 = \operatorname{atan2}(t_y,t_x)
          - \operatorname{atan2}\!\left(\ell_2\sin\theta_2,\;
          \ell_1+\ell_2\cos\theta_2\right).
\]

Untuk target (4, 1), \(\ell_1=3,\ell_2=2\):

- \(d=\sqrt{17}=4.123\), dan \(1 \le 4.123 \le 5\) → terjangkau.
- \(\cos\theta_2=(17-9-4)/12=1/3\) → \(\theta_2=\pm70.53°\).
- Solusi **elbow-up**: \(\theta_1=-13.18°\), \(\theta_2=+70.53°\).
- Solusi **elbow-down**: \(\theta_1=+41.25°\), \(\theta_2=-70.53°\).
- Keduanya diverifikasi dengan FK; error posisi \(\sim10^{-16}\).

`ik.py` sekarang punya `elbow_up=False` dan
`solve_two_bone_ik_both()`. Ini adalah perbaikan yang didorong pitfall
"target tidak terjangkau / solusi cermin": jangan hanya meng-clamp
`cos θ2`; cek reachability lebih dulu dan lempar `UnreachableTarget`.

### 2.4 Spline Catmull–Rom pada jalur sendiri

Untuk \(t\in[0,1]\), rumus yang dipakai (segmen P1→P2, dengan P0 dan P3
sebagai tetangga):

\[
\begin{aligned}
q(t)&=\frac12\Bigl[2P_1+(-P_0+P_2)t\\
&\qquad +(2P_0-5P_1+4P_2-P_3)t^2+(-P_0+3P_1-3P_2+P_3)t^3\Bigr].
\end{aligned}
\]

Sifat penting: \(q(0)=P_1\), \(q(1)=P_2\) (melewati titik kontrol),
tangen di ujung ditentukan P0/P3 (sambungan mulus/C1), dan kurva tidak
melewati P0/P3. Ini berbeda dari Bézier yang hanya melewati titik ujung.

Jalur sendiri `data/my_camera_path.json`: **7 titik kontrol** pada busur
setengah lingkaran radius 9, tinggi dasar 3, dengan bump tinggi 1.5 di tengah:

| i | x | y | z |
|---:|---:|---:|---:|
| P0 | 9.000 | 3.000 | 0.000 |
| P1 | 7.794 | 3.750 | 4.500 |
| P2 | 4.500 | 4.299 | 7.794 |
| P3 | 0.000 | 4.500 | 9.000 |
| P4 | −4.500 | 4.299 | 7.794 |
| P5 | −7.794 | 3.750 | 4.500 |
| P6 | −9.000 | 3.000 | 0.000 |

Dengan `samples_per_segment=10`, 7 titik → **61 sampel**. Titik awal dan
akhir tepat sama dengan P0/P6; titik ke-30 tepat sama dengan P3. Tabel
lengkap ada di `data/my_camera_path_samples.csv`.

### 2.5 Quaternion, slerp, dan shortest path

Quaternion untuk rotasi sudut \(\alpha\) tentang sumbu unit \(\hat a\):

\[
q=\left(\cos\frac{\alpha}{2},\; \hat a\sin\frac{\alpha}{2}\right),
\qquad \|q\|=1.
\]

Slerp antara \(q_0,q_1\):

\[
\operatorname{slerp}(q_0,q_1,t)=
\frac{\sin((1-t)\theta)}{\sin\theta}q_0+
\frac{\sin(t\theta)}{\sin\theta}q_1,
\qquad \cos\theta=q_0\cdot q_1.
\]

Jika \(q_0\cdot q_1<0\), negasikan salah satu quaternion lebih dulu supaya
menempuh busur pendek (kode `slerp()` melakukannya). Untuk E4,
\(q_0=(1,0,0,0)\), \(q_1=(\cos45°,0,\sin45°,0)\), \(t=0.4\):
hasilnya \((0.9511,0,0.3090,0)\), setara rotasi **36° = 0.4×90°** tentang +Y.
Slerp berkecepatan sudut konstan karena kedua koefisiennya berada di busur
great-circle, bukan garis lurus antar komponen.

### 2.6 Gimbal lock: urutan asli dan urutan alternatif

**Urutan asli** \(R=R_z(\text{roll})R_y(\text{yaw})R_x(\text{pitch})\).
Sumbu tengah adalah **Y (yaw)**. Pada yaw = 90°, \(R_y(90°)\) mengirim sumbu X
ke −Z, sehingga rotasi pitch (X) dan roll (Z) menjadi rotasi tentang sumbu
world yang sama. Hanya **pitch − roll** yang teramati.

Bukti numerik (tiga pasangan dengan pitch−roll = 10°, yaw = 90°):

```text
max|M(20,90,10) - M(15,90,5)| = 1.11e-16
max|M(20,90,10) - M(10,90,0)| = 1.06e-17
```

**Urutan alternatif** \(R=R_x(\alpha)R_z(\beta)R_y(\gamma)\) (produk
"RxRzRy"). Sumbu tengah adalah **Z (beta)**. Pada \(\beta=90°\),

\[
R_x(\alpha)R_z(90°)R_y(\gamma)=R_x(\alpha-\gamma)R_z(90°),
\]

jadi hanya **alpha − gamma** yang teramati. Hasil numerik:

```text
beta=90, (20,90,10) vs (15,90,5): 1.11e-16
beta=90, (20,90,10) vs (10,90,0): 1.06e-17
kontrol negatif gamma=90 (Y):     0.086492   <- TIDAK terkunci
```

Jadi untuk urutan ini sumbu yang terkunci adalah **Z**, bukan Y (yaw).
Pelajaran: sumbu lock bergantung pada **urutan komposisi**, bukan pada nama
"pitch/yaw/roll" yang kita hafal.

### 2.7 Diagnosis dan perbaikan foot-slide

Root digerakkan dengan kecepatan scripted \(v_s\):

\[
d_{\text{root}}(t)=v_s t.
\]

Animasi sendiri meng-encode stride per cycle \(S\) dan cycle rate \(f\):

\[
d_{\text{animasi}}(t)=S f t.
\]

Foot-slide adalah selisihnya:

\[
\boxed{\text{gap}(t)=(v_s-Sf)\,t}.
\]

Dengan \(S=1.0\) m/cycle dan \(f=1.0\) cycle/s, kecepatan animasi = 1.0 m/s.
Bug memakai \(v_s=1.5\) m/s:

| t | root | animasi | gap |
|---:|---:|---:|---:|
| 0 s | 0.00 | 0.00 | +0.00 |
| 1 s | 1.50 | 1.00 | +0.50 |
| 2 s | 3.00 | 2.00 | +1.00 |
| 3 s | 4.50 | 3.00 | +1.50 |
| 4 s | 6.00 | 4.00 | +2.00 |
| 5 s | 7.50 | 5.00 | **+2.50** |

Perbaikan: set \(v_s=Sf=1.0\) m/s. Gap menjadi **0.00 m pada setiap sampel**;
bukan "lebih kecil", tetapi tepat nol. Ini keluaran `foot_slide_bug.py` setelah
perbaikan:

| t | root | animasi | gap |
|---:|---:|---:|---:|
| 0 s | 0.00 | 0.00 | +0.00 |
| 1 s | 1.00 | 1.00 | +0.00 |
| 2 s | 2.00 | 2.00 | +0.00 |
| 3 s | 3.00 | 3.00 | +0.00 |
| 4 s | 4.00 | 4.00 | +0.00 |
| 5 s | 5.00 | 5.00 | +0.00 |

Perhatikan bahwa yang berubah hanya kecepatan root; panjang langkah animasi
tidak “dikoreksi” dengan angka tebakan. Rumusnya yang menentukan: root harus
menempuh jarak yang sama dengan yang sudah dienkode animasi.

**Variasi stride di tengah jalan** (Lab 2 item 4): stride berubah dari 1.0
menjadi 1.4 m/cycle pada t=2.5 s. Jarak animasi yang benar adalah integral
piecewise:

\[
d_{\text{animasi}}(5)=1.0(2.5)+1.4(2.5)=6.0\text{ m}.
\]

Root konstan 1.0 m/s hanya menempuh 5.0 m → gap **−1.00 m**. Jika root
mengikuti profil stride animasi, gap kembali **0.00 m**. Ini menunjukkan
bahwa "kecepatan benar" bukan satu angka ajaib; ia harus dibaca dari profil
animasi.

### 2.8 Perbaikan lain yang didorong pitfall

1. **Solusi elbow-down** di `ik.py` — membuktikan kedua solusi cermin
   mencapai target yang sama, bukan hanya satu.
2. **Renormalisasi quaternion** — 20.000 komposisi tanpa renormalisasi
   menghasilkan drift \(|\|q\|-1|=4.48\times10^{-13}\); dengan renormalisasi
   tiap 100 langkah, drift = 0.00. `slerp()` sendiri sudah menormalisasi
   hasilnya, tetapi komposisi manual tetap perlu dijaga.
3. **Urutan Euler di Godot** — `Node3D.rotation` default-nya YXZ, bukan
   `RzRyRx`. Lihat bagian 3.3; ini adalah pitfall "jangan asumsikan sumbu
   lock" yang sama dalam bentuk kode engine.

### 2.9 Hasil `python tests.py`

```text
ALL CHECKS PASSED (76 ok)
```

76 = 40 pemeriksaan acuan dosen + 36 pemeriksaan tambahan Lab 1–2
(rantai 3-bone, IK dua solusi, spline sendiri, urutan Euler alternatif,
drift quaternion, variasi stride).

---

## 3. Lab 3 — Scene Godot dan keputusan dengan prediksi

### 3.1 Isi scene

`godot_project/scenes/Main.tscn` berisi:

- **Arm** — lengan 3-bone primitif (CapsuleMesh), pose FK 25°/−55°/70°;
  tekan **Space** untuk mode IK. Target IK adalah tip FK, sehingga mode IK
  harus mengembalikan pose yang hampir sama (cross-check).
- **CameraPath** — Path3D yang di-bake dari 7 titik kontrol
  `data/my_camera_path.json` (61 sampel Catmull–Rom), dengan PathFollow3D dan
  PathCamera yang selalu `look_at` candi.
- **Walker** — stick figure yang berjalan; bug foot-slide 1.5 m/s, tekan
  **F** untuk kecepatan benar 1.0 m/s.
- **TempleBlockout** — candi prosedural dari primitive mesh.
- **GimbalLockDemo** — kubus Euler (merah) vs kubus quaternion/slerp (biru).

**Sumber aset:** semua mesh dibangun prosedural dari primitive Godot
(`CapsuleMesh`, `BoxMesh`, `SphereMesh`, `CylinderMesh`); tidak ada aset
eksternal. Jika Anda mengganti dengan model Mixamo/Sketchfab, catat sumber,
lisensi (CC0/CC-BY), dan tautannya di laporan.

### 3.2 Prediksi tertulis (sebelum diuji)

Untuk rig/lengan dengan urutan \(R_z(\text{roll})R_y(\text{yaw})R_x(\text{pitch})\):

- Orientasi yang **gagal** dicapai dengan bersih oleh Euler: **yaw = 90°**,
  karena pitch dan roll menjadi satu derajat kebebasan yang sama.
  Contoh: (pitch, yaw, roll) = (20°, 90°, 10°) dan (15°, 90°, 5°) harus
  menghasilkan matriks yang identik; hanya pitch−roll = 10° yang terlihat.
- Versi quaternion/slerp **tidak gagal**: ia bisa mencapai orientasi antara
  tanpa singularitas.

Prediksi angka: selisih matriks ~\(10^{-16}\) di Python double, bukan sekadar
"terlihat mirip". Di Godot, `Basis` memakai float 32-bit, jadi "nol" yang
terukur adalah orde \(10^{-8}\) (epsilon float32) — tetap sekitar lima juta
kali lebih kecil daripada kontrol negatif. Untuk urutan alternatif
\(R_x R_z R_y\), prediksi lock ada di **beta = 90°** (sumbu Z), dan kontrol
negatif di gamma = 90° (Y) harus **tidak** nol (~0.0865).

### 3.3 Jebakan urutan Euler di Godot

Godot's `Node3D.rotation` memakai urutan default **YXZ**. Kalau kita menulis

```gdscript
rotation = Vector3(deg_to_rad(pitch), deg_to_rad(yaw), deg_to_rad(roll))
```

maka yang terkunci adalah **pitch**, bukan yaw. Karena itu
`gimbal_lock_demo.gd` membangun `Basis` secara eksplisit:

```gdscript
var rz := Basis(Vector3(0, 0, 1), deg_to_rad(roll_deg))
var ry := Basis(Vector3(0, 1, 0), deg_to_rad(yaw_deg))
var rx := Basis(Vector3(1, 0, 0), deg_to_rad(pitch_deg))
return rz * ry * rx
```

Ini memaksa urutan yang sama dengan `quaternion.py`. Di Output panel, skrip
mencetak empat selisih matriks (dua untuk urutan asli, dua untuk urutan
alternatif) supaya prediksi bisa dibandingkan dengan pengukuran.

### 3.4 Cara menjalankan dan mengukur

1. Buka `godot_project/project.godot` di Godot 4.2+.
2. Buka `scenes/Main.tscn`, tekan **F5**.
3. Baca Output panel: baris `Godot RzRyRx ...` dan `Godot RxRzRy ...`.
4. Isi tabel pengukuran di `godot_project/PREDIKSI_LAB3.md`.
5. Tekan **Space** untuk cross-check IK→FK; **C** untuk ganti kamera;
   **F** untuk memperbaiki foot-slide.
6. Ekspor build Web/desktop (Project → Export), lalu catat link/berkasnya.

**Status verifikasi:** scene sudah dijalankan **headless** dengan Godot
4.7.2 (300 frame, exit code 0, tanpa error). Output aktual:

```text
3-bone FK angles = [25.0, -55.0, 70.0]
3-bone IK angles = (24.99999, -55.0, 70.00001)
foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946
```

Build Web sudah diekspor ke `godot_project/build/web/index.html` dengan
Godot 4.7.2, disajikan lewat `python3 -m http.server` (HTTP 200,
`application/wasm`), lalu dimuat di Chrome 158 headless (WebGL2/SwiftShader).
Canvas 1280×800 muncul, output console sama dengan headless Godot, dan
tombol **C/Space/F** merespons. **Space** mencetak
`IK pose angles = (24.99999, -55.0, 70.00001)` lalu
`FK pose angles = [25.0, -55.0, 70.0]`; log keyboard ada di
`godot_project/build/screenshots/keyboard_test.log`, screenshot di folder
yang sama. Yang belum: inspeksi dengan mata di editor berjendela dan browser
berjendela. Jalankan langkah 1–6 untuk itu.

### 3.5 Refleksi: apa yang diambil engine, apa yang tetap dipikirkan

Godot mengambil alih **penyimpanan hierarki transformasi** (setiap bone adalah
`Node3D`, world = parent × local), **interpolasi posisi kamera** lewat
`Curve3D`/`PathFollow3D`, **pemutaran animasi** lewat `AnimationPlayer`, dan
**skinning** jika memakai `Skeleton3D`. Engine juga menyediakan `Quaternion`
dan `Basis` yang sudah stabil secara numerik, sehingga kita tidak menulis
ulang perkalian matriks 4×4.

Yang tetap harus dipikirkan sendiri adalah **keputusan representasi dan
urutan**: apakah rotasi disimpan sebagai Euler atau quaternion, urutan
komposisi mana yang dipakai, sumbu mana yang terkunci pada 90°, apakah jalur
kamera cukup C1 atau butuh C2, dan apakah kecepatan root sudah sama dengan
stride animasi. Engine tidak bisa menebak bahwa `rotation = Vector3(pitch,
yaw, roll)` di Godot memakai YXZ; kalau kita salah memilih, lock terjadi di
sumbu yang salah dan scene tetap "terlihat berputar". Karena itu kita membangun
`Basis` eksplisit dan menulis prediksi numerik sebelum menjalankan scene.
Inilah pembagian kerja yang sehat: engine mengurus eksekusi real-time,
mahasiswa mengurus matematika dan keputusan representasinya.

### 3.6 Rekonsiliasi prediksi vs hasil

Setelah menjalankan, isi tabel ini:

| Pemeriksaan | Prediksi Python | Hasil Godot (float32) | Cocok? |
|---|---:|---:|---|
| RzRyRx yaw=90 pasangan 1 | 1.11e−16 | 4.47e−8 | ya (≈0 float32) |
| RzRyRx yaw=90 pasangan 2 | 1.06e−17 | 2.98e−8 | ya (≈0 float32) |
| RxRzRy beta=90 pasangan 1 | 1.11e−16 | 4.47e−8 | ya (≈0 float32) |
| RxRzRy gamma=90 (kontrol negatif) | 0.086492 | 0.0864924 | ya |

Jika hasil Godot berbeda jauh, periksa: apakah `Basis` benar-benar dikalikan
`rz * ry * rx`; apakah sudut sudah dalam radian (`deg_to_rad`); apakah kubus
memakai `basis`, bukan `rotation` dengan urutan default.

### 3.7 Bukti visual build Web

Build Web dimuat di Chrome 158 headless (WebGL2/SwiftShader), canvas
1280×800. Empat tangkapan layar ada di `godot_project/build/screenshots/`:

| Berkas | Kondisi |
|---|---|
| `01_spline_camera.png` | kamera spline, candi + lengan + walker |
| `02_overview_after_C.png` | setelah tombol **C** (kamera overview) |
| `03_arm_after_Space.png` | setelah **Space** (pose IK) |
| `04_foot_fix_after_F.png` | setelah **F** (penanda kaki hijau) |

Log keyboard: `godot_project/build/screenshots/keyboard_test.log`. Setelah
Space, browser console mencetak
`IK pose angles = (24.99999, -55.0, 70.00001)` dan
`FK pose angles = [25.0, -55.0, 70.0]` — bukti bahwa input keyboard sampai
ke scene dan toggle IK→FK bekerja.

![Kamera spline](godot_project/build/screenshots/01_spline_camera.png)

![Setelah C](godot_project/build/screenshots/02_overview_after_C.png)

![Setelah Space](godot_project/build/screenshots/03_arm_after_Space.png)

![Setelah F](godot_project/build/screenshots/04_foot_fix_after_F.png)

---

## 4. Keterbatasan

Dua kondisi konkret yang diminta A4:

1. **Rantai cukup panjang untuk IK iteratif.** Jika lengan ini diganti rantai
   5+ bone dengan target 3D dan joint limit, closed-form 2-bone tidak cukup;
   perlu CCD/FABRIK atau `SkeletonIK3D`/`SkeletonModifier3D`.
2. **Jalur kamera butuh kontinuitas C2.** Catmull–Rom hanya C1; jika kamera
   harus melewati titik kontrol tanpa lonjakan percepatan, perlu cubic
   B-spline/easing atau kurva yang eksplisit C2.

Keterbatasan lain:

3. **Jalur kamera tidak closed-loop.** 7 titik membentuk busur 180°, bukan
   lingkaran penuh; ujung jalur tidak menyambung mulus ke awal. Untuk loop
   penuh, perlu konvensi closed Catmull–Rom (titik hantu pertama = titik
   terakhir).
4. **Aset primitive, bukan karakter ter-rig.** Tidak ada skinning, klip
   animasi nyata, atau root-motion curve; walker adalah demonstrasi sintetis.
   Jika Anda memakai model Mixamo, hasilnya lebih kaya tetapi lisensi/sumber
   harus dicatat.
5. **Godot sudah diverifikasi headless, diekspor, dan diuji di browser
   headless.** Scene berjalan 300 frame tanpa error; output numeriknya cocok;
   `godot_project/build/web/index.html` dibuat dengan Godot 4.7.2 (Web,
   non-threaded); build disajikan lewat `python3 -m http.server` dan dimuat
   di Chrome 158 headless (WebGL2/SwiftShader). Canvas 1280×800 tampil,
   console mencetak angka yang sama, dan tombol C/Space/F merespons.
   Screenshot: `godot_project/build/screenshots/`. Yang belum: inspeksi
   dengan mata di editor berjendela dan browser berjendela.
6. **Uji browser memakai Chrome headless, bukan browser berjendela.**
   Rendering software WebGL bisa berbeda dari GPU asli (warna/antialiasing),
   dan pengujian keyboard otomatis tidak sama dengan mencoba sendiri. Buka
   `godot_project/build/web/index.html` lewat server lokal untuk verifikasi
   manual sebelum mengumpulkan.

---

## 5. Persiapan viva

**T: Mengapa sudut lokal, bukan global?**  
J: Karena rig adalah pohon transformasi. World anak = world induk × lokal
anak. Dengan lokal, memindahkan induk otomatis memindahkan anak; animator
meng-keyframe tekukan relatif; tidak perlu menghitung ulang semua global.

**T: Apa yang berubah jika rantai ini punya lima bone, bukan dua/tiga?**  
J: FK tetap loop yang sama (jumlahkan sudut lokal, langkah sepanjang arah
global). IK closed-form 2-bone tidak cukup; rantai 5 bone punya lebih banyak
DOF daripada persamaan, jadi butuh solver iteratif (CCD/FABRIK), joint limit,
dan sering solusi tidak unik.

**T: Sumbu mana yang terkunci?**  
J: Tergantung urutan. Untuk \(R_zR_yR_x\), sumbu tengah Y (yaw) terkunci pada
90°; hanya pitch−roll teramati. Untuk \(R_xR_zR_y\), sumbu tengah Z (beta)
terkunci; hanya alpha−gamma. Jangan menghafal "pitch selalu lock".

**T: Mengapa slerp, bukan lerp Euler/matriks?**  
J: Lerp komponen Euler/matriks tidak berjalan di bola rotasi; kecepatan sudut
tidak konstan dan bisa melewati orientasi aneh. Slerp menelusuri great-circle
pada bola unit quaternion dengan kecepatan sudut konstan, dan menangani
`q` vs `−q` dengan memilih busur pendek.

**T: Bagaimana membuktikan foot-slide, bukan hanya "kelihatan salah"?**  
J: Definisikan gap(t) = root_distance(t) − animation_distance(t). Cetak
setiap sampel; sebelum perbaikan gap tumbuh 0.5 m/s, setelah perbaikan tepat
0 pada setiap sampel. Di Godot, penanda kaki merah/hijau memberi bukti visual
yang bisa diukur.

**T: Apa yang terjadi jika target IK tidak terjangkau?**  
J: Jangan clamp `cos θ2` diam-diam. Cek \(d\) di luar
\([|l_1-l_2|, l_1+l_2]\), lempar `UnreachableTarget`; clamp hanya untuk
keamanan float setelah reachability lolos.

**T: Derajat atau radian?**  
J: API publik modul memakai derajat (nama variabel `_deg`), tetapi
`math.cos/sin/acos/atan2` memakai radian. Konversi di batas: `math.radians`
sebelum trigonometri, `math.degrees` setelah inverse trigonometri. Di Godot:
`deg_to_rad`/`rad_to_deg`.

**T: Mengapa Godot default rotation order penting?**  
J: `Node3D.rotation` default YXZ, bukan `RzRyRx`; kalau tidak diset, lock
terjadi di pitch. Solusinya membangun `Basis` eksplisit atau set
`rotation_order` yang benar.

---

## 6. Reproducibility

### 6.1 Perintah Python

```bash
# jalankan dari folder proyek (Module4)
python3 --version          # 3.11.0
python3 fk.py
python3 ik.py
python3 spline.py
python3 quaternion.py
python3 foot_slide_bug.py
python3 my_lab4.py         # bukti Lab 1-2 + CSV
python3 tests.py           # ALL CHECKS PASSED (76 ok)
```

### 6.2 Output ringkas yang diharapkan

```text
# fk.py (referensi)
elbow = (2.598, 1.500)  global angle = 30.0 deg
hand  = (2.598, 3.500)  global angle = 90.0 deg

# fk.py (rantai sendiri)
tip   = (67.600, 10.213)  global angle = 40.0 deg

# ik.py
theta1 = -13.18 deg, theta2 = 70.53 deg, error = 4.44e-16
elbow-down: theta1 = 41.25 deg, theta2 = -70.53 deg, error = 1.11e-16

# spline.py
q(0.5) = (3.000, 1.000)
my path: 7 control points -> 61 sampled points

# quaternion.py
slerp = (0.9511, 0.0000, 0.3090, 0.0000), angle 36.00 deg
gimbal lock yaw=90: 1.11e-16 / 1.06e-17
alt order beta=90: 1.11e-16 / 1.06e-17; Y control: 0.086492

# foot_slide_bug.py
buggy = 2.50 m, fixed = 0.00 m
variable stride: gap -1.00 m -> 0.00 m when following animation

# tests.py
ALL CHECKS PASSED (76 ok)
```

### 6.3 Godot

```bash
Godot --headless --path godot_project --quit-after 300
# exit code 0; output:
# 3-bone FK angles = [25.0, -55.0, 70.0]
# 3-bone IK angles = (24.99999, -55.0, 70.00001)
# foot-slide: buggy speed = 1.5, correct speed = stride*rate = 1.0
# Godot RzRyRx yaw=90 lock: max|M1-M2| = 0.00000004470348
# Godot RzRyRx yaw=90 lock: max|M1-M3| = 0.00000002980232
# Godot RxRzRy beta=90 lock: max|M1-M2| = 0.00000004470348
# Godot RxRzRy gamma=90 (Y, not locked): max|M1-M2| = 0.0864924415946

# Web export (sudah dilakukan)
Godot --headless --path godot_project --export-release "Web" build/web/index.html
# exit code 0; menghasilkan:
# godot_project/build/web/index.html  (5.4 KB)
# godot_project/build/web/index.wasm  (38 MB)
# godot_project/build/web/index.pck   (20 KB)

# Uji build Web di Chrome 158 headless (WebGL2/SwiftShader):
# canvas 1280x800, console sama dengan headless Godot,
# tombol C/Space/F merespons.
# Screenshot: godot_project/build/screenshots/01..04_*.png
```

Baris "Verified": Godot 4.7.2.stable, macOS, 9 Desember 2026, headless
300 frame exit 0, Web export exit 0, dan build Web berhasil dimuat di
Chrome headless. Inspeksi dengan mata di editor/browser berjendela masih
perlu dilakukan; lihat `godot_project/VERIFIKASI.md`.

---

## 7. Checklist sebelum dikumpulkan

- [ ] Isi NIM dan tanggal praktikum (versi Godot sudah 4.7.2).
- [x] Rantai rancangan: opsi "tulis jelas" sudah dipenuhi di §1.1 dan catatan
      pembuka — ukuran 36/28/14 cm adalah **rancangan**, bukan hasil ukur
      objek nyata. (9 Desember 2026)
- [x] Jalankan `python3 tests.py` → 76 ok. (9 Desember 2026)
- [x] Jalankan `python3 my_lab4.py`, simpan output/CSV. (9 Desember 2026)
- [ ] Buka Godot editor, cek visual, dan isi tabel final di `PREDIKSI_LAB3.md`
      (angka headless sudah terisi; ganti dengan angka editor jika berbeda).
- [x] Ekspor build Web; berkas di `godot_project/build/web/`. (9 Desember 2026)
- [x] Buka build Web di Chrome headless, cek kamera dan tombol Space/C/F.
      Screenshot: `godot_project/build/screenshots/`. (9 Desember 2026)
- [ ] Cek ulang build Web di browser berjendela.
- [x] Pastikan tidak ada klaim "sudah dijalankan di Godot" jika belum.
- [x] Siapkan satu commit/berkas yang bisa dijelaskan di viva: mengapa lokal,
      mengapa urutan itu yang lock, mengapa gap nol setelah fix.
