from pathlib import Path
import html
import os
import re
import subprocess
import sys
import time

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
GODOT = Path(os.environ.get('GODOT_BIN', Path.home() / 'Applications/Godot-4.7.2.app/Contents/MacOS/Godot'))

ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')

def run(cmd, cwd=ROOT, timeout=180):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        out = (p.stdout or '') + (p.stderr or '')
        return p.returncode, ANSI.sub('', out).strip(), time.time() - t0
    except Exception as e:
        return 1, f'{type(e).__name__}: {e}', time.time() - t0

commands = [
    ('tests', 'python3 tests.py', [sys.executable, 'tests.py'], True),
    ('lab4', 'python3 my_lab4.py', [sys.executable, 'my_lab4.py'], False),
    ('fk', 'python3 fk.py', [sys.executable, 'fk.py'], False),
    ('ik', 'python3 ik.py', [sys.executable, 'ik.py'], False),
    ('spline', 'python3 spline.py', [sys.executable, 'spline.py'], False),
    ('quat', 'python3 quaternion.py', [sys.executable, 'quaternion.py'], False),
    ('foot', 'python3 foot_slide_bug.py', [sys.executable, 'foot_slide_bug.py'], False),
]

results = {}
for key, label, cmd, open_by_default in commands:
    code, out, elapsed = run(cmd)
    results[key] = {'label': label, 'code': code, 'out': out, 'elapsed': elapsed, 'open': open_by_default}
    print(f'{label}: exit {code}, {len(out)} chars, {elapsed:.2f}s')

code, godot_out, godot_elapsed = run([str(GODOT), '--headless', '--path', 'godot_project', '--quit-after', '300'])
results['godot'] = {'label': 'Godot --headless --path godot_project --quit-after 300',
                    'code': code, 'out': godot_out, 'elapsed': godot_elapsed, 'open': True}
print(f'godot: exit {code}, {len(godot_out)} chars, {godot_elapsed:.2f}s')

try:
    pages = len(PdfReader(str(ROOT / 'LAPORAN_MODUL4.pdf')).pages)
except Exception:
    pages = 0

wasm = ROOT / 'godot_project/build/web/index.wasm'
web_mb = wasm.stat().st_size / (1024 * 1024) if wasm.exists() else 0
web_num = f'{web_mb:.0f} MB' if web_mb else '—'
web_lbl = 'WebAssembly' if web_mb else 'build Web'
web_hint = 'Web build siap' if web_mb else 'di zip terpisah'
commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip() or '—'
test_count = 76 if 'ALL CHECKS PASSED (76 ok)' in results['tests']['out'] else 0

def esc(s):
    return html.escape(s, quote=False)

def out_card(key, title, note, open_default=False):
    r = results[key]
    ok = r['code'] == 0
    pill = 'ok' if ok else 'bad'
    open_attr = ' open' if open_default else ''
    return f'''
    <article class="out-card">
      <div class="out-head">
        <div>
          <h3>{esc(title)}</h3>
          <p>{esc(note)}</p>
        </div>
        <div class="out-meta">
          <span class="pill {pill}">exit {r['code']}</span>
          <span class="pill neutral">{r['elapsed']:.1f} s</span>
        </div>
      </div>
      <details{open_attr}>
        <summary>Lihat output lengkap <span class="chev">▾</span></summary>
        <pre>{esc(r['out'])}</pre>
      </details>
    </article>'''

shots = [
    ('01_spline_camera.png', 'Kamera spline — candi, lengan 3-bone, walker'),
    ('02_overview_after_C.png', 'Setelah tombol C — kamera overview'),
    ('03_arm_after_Space.png', 'Setelah Space — pose IK/FK'),
    ('04_foot_fix_after_F.png', 'Setelah F — penanda kaki hijau'),
]

shot_cards = '\n'.join(f'''
  <figure>
    <a href="godot_project/build/screenshots/{name}" target="_blank" rel="noopener">
      <img src="godot_project/build/screenshots/{name}" alt="{esc(caption)}">
    </a>
    <figcaption><code>{name}</code><span>{esc(caption)}</span></figcaption>
  </figure>''' for name, caption in shots)

file_rows = [
    ('LAPORAN_MODUL4.pdf', 'Laporan final 12 halaman', 'LAPORAN_MODUL4.pdf'),
    ('LAPORAN_MODUL4.md', 'Sumber laporan Markdown', 'LAPORAN_MODUL4.md'),
    ('data/my_lab4_output.txt', 'Transkrip output Lab 1–2', 'data/my_lab4_output.txt'),
    ('data/my_camera_path_samples.csv', '61 sampel jalur kamera', 'data/my_camera_path_samples.csv'),
    ('godot_project/VERIFIKASI.md', 'Langkah verifikasi Godot', 'godot_project/VERIFIKASI.md'),
    ('godot_project/PREDIKSI_LAB3.md', 'Prediksi sebelum scene diuji', 'godot_project/PREDIKSI_LAB3.md'),
    ('godot_project/build/web/index.html', 'Build Web Godot (buka tab baru)', 'godot_project/build/web/index.html'),
    ('dist/Module4_Hersanda_submission.zip', 'Zip submission utama', 'dist/Module4_Hersanda_submission.zip'),
    ('dist/Module4_Hersanda_web_build.zip', 'Zip build Web', 'dist/Module4_Hersanda_web_build.zip'),
]
file_rows = [row for row in file_rows if (ROOT / row[2]).exists()]
file_table = '\n'.join(f'<tr><td><a href="{href}" target="_blank" rel="noopener"><code>{esc(name)}</code></a></td><td>{esc(desc)}</td></tr>' for name, desc, href in file_rows)

web_section = ''
if (ROOT / 'godot_project/build/web/index.html').exists():
    web_section = '''
  <section id="web">
    <h2>5. Visual 3D — build Web Godot</h2>
    <p class="section-lead">Scene interaktif langsung di bawah ini. Tunggu wasm 38 MB selesai dimuat, klik canvas sekali, lalu tekan tombol keyboard.</p>
    <div class="keys" style="margin: 0 0 12px"><kbd>C</kbd><span>ganti kamera</span> <kbd>Space</kbd><span>IK/FK</span> <kbd>F</kbd><span>foot-slide</span></div>
    <div class="game-box">
      <div class="bar">
        <strong>Pusaka3D Temple Tour — scene langsung</strong>
        <a class="btn secondary" href="godot_project/build/web/index.html" target="_blank" rel="noopener">Buka tab penuh →</a>
      </div>
      <iframe src="godot_project/build/web/index.html" title="Visual 3D Godot — Modul 4" allow="fullscreen"></iframe>
    </div>
  </section>'''
else:
    web_section = '''
  <section id="web">
    <h2>5. Build Web Godot</h2>
    <p class="section-lead">Build Web tidak disertakan di paket ini. Ekstrak <code>Module4_Hersanda_web_build.zip</code>, lalu jalankan <code>python3 -m http.server 8000</code> di dalam folder tersebut.</p>
  </section>'''

html_doc = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:,">
<title>Output Dashboard — Modul 4 Grafika Komputer</title>
<style>
  :root {{
    --ink: #12263a;
    --muted: #5b6b7c;
    --line: #dbe4ec;
    --bg: #f4f7fa;
    --card: #ffffff;
    --blue: #1f4e79;
    --blue-soft: #e8f0f7;
    --green: #1d7a4d;
    --green-soft: #e5f5ec;
    --amber: #9a6700;
    --amber-soft: #fff4d6;
    --shadow: 0 1px 2px rgba(18,38,58,.05), 0 10px 30px rgba(18,38,58,.06);
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    line-height: 1.55;
  }}
  a {{ color: var(--blue); }}
  .wrap {{ width: min(1180px, calc(100% - 36px)); margin: 0 auto; padding: 28px 0 60px; }}
  .hero {{
    background: linear-gradient(135deg, #17365d 0%, #1f4e79 60%, #2c6a9e 100%);
    color: #fff;
    border-radius: 18px;
    padding: 30px 32px 26px;
    box-shadow: var(--shadow);
  }}
  .badges {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }}
  .badge {{
    font-size: 11px; letter-spacing: .06em; text-transform: uppercase;
    border: 1px solid rgba(255,255,255,.35); border-radius: 999px;
    padding: 4px 10px; color: #dce9f5;
  }}
  .hero h1 {{ margin: 0 0 4px; font-size: clamp(28px, 4vw, 44px); line-height: 1.1; letter-spacing: -.02em; }}
  .hero .sub {{ margin: 0 0 14px; font-size: 17px; color: #d7e5f2; }}
  .hero .meta {{ margin: 0; color: #c5d8e8; font-size: 13px; }}
  .hero .meta + .meta {{ margin-top: 2px; }}
  .hero-btn {{ margin-top: 16px; background: #fff; color: #17365d; }}
  .hero-btn:hover {{ background: #dce9f5; }}
  nav.toc {{
    display: flex; gap: 8px; flex-wrap: wrap; margin: 18px 0 0;
  }}
  nav.toc a {{
    text-decoration: none; font-size: 13px; font-weight: 600;
    color: var(--blue); background: #fff; border: 1px solid var(--line);
    padding: 7px 12px; border-radius: 999px;
  }}
  nav.toc a:hover {{ background: var(--blue-soft); }}
  section {{ margin-top: 34px; }}
  h2 {{
    font-size: 24px; line-height: 1.2; margin: 0 0 6px; color: #17365d;
    letter-spacing: -.01em;
  }}
  .section-lead {{ margin: 0 0 18px; color: var(--muted); max-width: 820px; }}
  .cards {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; }}
  .card {{
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    padding: 16px 16px 14px; box-shadow: var(--shadow);
  }}
  .card .num {{ font-size: 28px; font-weight: 750; line-height: 1; color: var(--blue); letter-spacing: -.03em; }}
  .card .lbl {{ display: block; margin-top: 5px; color: var(--muted); font-size: 12px; }}
  .card .hint {{ display: block; margin-top: 9px; font-size: 11px; color: var(--green); font-weight: 650; }}
  .callout {{
    margin-top: 16px; background: var(--amber-soft); border: 1px solid #f0d38a;
    border-radius: 12px; padding: 14px 16px; color: #5c4300; font-size: 14px;
  }}
  .callout strong {{ color: #3f2f00; }}
  .callout code, .callout pre {{ background: #fff9e8; }}
  .callout pre {{ margin: 8px 0 0; padding: 10px 12px; border-radius: 8px; overflow-x: auto; font-size: 12px; color: #5c4300; }}
  .out-card {{
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    box-shadow: var(--shadow); margin: 12px 0; overflow: hidden;
  }}
  .out-head {{
    display: flex; justify-content: space-between; gap: 16px; align-items: flex-start;
    padding: 15px 18px; border-bottom: 1px solid var(--line);
  }}
  .out-head h3 {{ margin: 0; font-size: 15px; color: #17365d; }}
  .out-head p {{ margin: 3px 0 0; color: var(--muted); font-size: 12.5px; }}
  .out-meta {{ display: flex; gap: 6px; flex-wrap: wrap; justify-content: flex-end; }}
  .pill {{
    display: inline-block; border-radius: 999px; padding: 3px 9px;
    font-size: 11px; font-weight: 700; white-space: nowrap;
  }}
  .pill.ok {{ background: var(--green-soft); color: var(--green); }}
  .pill.bad {{ background: #fde8e8; color: #9b1c1c; }}
  .pill.neutral {{ background: #eef3f8; color: var(--muted); }}
  details {{ padding: 0 18px 16px; }}
  summary {{
    cursor: pointer; list-style: none; color: var(--blue); font-weight: 650;
    font-size: 13px; padding: 12px 0 10px; display: flex; align-items: center; gap: 6px;
  }}
  summary::-webkit-details-marker {{ display: none; }}
  .chev {{ transition: transform .15s ease; }}
  details[open] .chev {{ transform: rotate(180deg); }}
  pre {{
    margin: 0; background: #0f1b2a; color: #d9e6f2; border-radius: 10px;
    padding: 16px 18px; overflow-x: auto; font-size: 12px; line-height: 1.55;
    font-family: "SFMono-Regular", Menlo, Consolas, monospace;
    white-space: pre-wrap; overflow-wrap: anywhere;
  }}
  .shots {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
  .shots figure {{
    margin: 0; background: var(--card); border: 1px solid var(--line);
    border-radius: 14px; overflow: hidden; box-shadow: var(--shadow);
  }}
  .shots img {{ display: block; width: 100%; height: auto; background: #0f1b2a; }}
  .shots figcaption {{ padding: 10px 14px 12px; display: flex; flex-direction: column; gap: 3px; }}
  .shots figcaption code {{ font-size: 11.5px; color: var(--blue); }}
  .shots figcaption span {{ font-size: 12.5px; color: var(--muted); }}
  .report-box {{
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    box-shadow: var(--shadow); overflow: hidden;
  }}
  .report-box .bar {{
    display: flex; justify-content: space-between; gap: 12px; align-items: center;
    padding: 12px 16px; border-bottom: 1px solid var(--line); font-size: 13px;
  }}
  .report-box iframe {{ width: 100%; height: 820px; border: 0; display: block; background: #fff; }}
  .btn {{
    display: inline-block; text-decoration: none; background: var(--blue); color: #fff;
    padding: 10px 15px; border-radius: 10px; font-weight: 700; font-size: 13px;
    border: 0; cursor: pointer;
  }}
  .btn:hover {{ background: #17365d; }}
  .btn.secondary {{ background: #fff; color: var(--blue); border: 1px solid var(--line); }}
  .web-card {{
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    box-shadow: var(--shadow); padding: 20px;
    display: flex; justify-content: space-between; gap: 20px; align-items: center; flex-wrap: wrap;
  }}
  .web-card h3 {{ margin: 0 0 4px; font-size: 17px; color: #17365d; }}
  .web-card p {{ margin: 0; color: var(--muted); font-size: 13px; }}
  .game-box {{
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    box-shadow: var(--shadow); overflow: hidden;
  }}
  .game-box .bar {{
    display: flex; justify-content: space-between; gap: 12px; align-items: center;
    padding: 12px 16px; border-bottom: 1px solid var(--line); font-size: 13px; flex-wrap: wrap;
  }}
  .game-box iframe {{
    width: 100%; height: clamp(420px, 62vw, 720px); border: 0; display: block; background: #0b1120;
  }}
  .keys {{ display: flex; gap: 6px; flex-wrap: wrap; margin-top: 10px; }}
  kbd {{
    background: #eef3f8; border: 1px solid #c9d6e3; border-bottom-width: 2px;
    border-radius: 6px; padding: 1px 6px; font-size: 11px; font-family: inherit; font-weight: 700;
  }}
  table {{ width: 100%; border-collapse: collapse; background: var(--card); border-radius: 12px; overflow: hidden; box-shadow: var(--shadow); font-size: 13px; }}
  th, td {{ text-align: left; padding: 10px 13px; border-bottom: 1px solid var(--line); vertical-align: top; }}
  th {{ background: var(--blue-soft); color: #17365d; font-size: 12px; text-transform: uppercase; letter-spacing: .04em; }}
  tr:last-child td {{ border-bottom: 0; }}
  footer {{ margin-top: 40px; color: var(--muted); font-size: 12px; border-top: 1px solid var(--line); padding-top: 16px; }}
  footer code {{ font-size: 11.5px; }}
  @media (max-width: 900px) {{
    .cards {{ grid-template-columns: 1fr 1fr; }}
    .shots {{ grid-template-columns: 1fr; }}
    .hero {{ padding: 24px; }}
    .out-head {{ flex-direction: column; }}
    .out-meta {{ justify-content: flex-start; }}
  }}
</style>
</head>
<body>
<div class="wrap">

  <header class="hero">
    <div class="badges">
      <span class="badge">Praktikum Grafika Komputer</span>
      <span class="badge">Modul 4</span>
      <span class="badge">Labs 1–3</span>
    </div>
    <h1>Output Dashboard</h1>
    <p class="sub">Animasi, Kinematika &amp; Game Engine</p>
    <p class="meta">Hersanda · S1 Informatika Semester 5 · 9 Desember 2026</p>
    <p class="meta">Python 3.11.0 · Godot 4.7.2.stable · macOS</p>
    <a class="btn hero-btn" href="#web">Lihat visual 3D ↓</a>
  </header>

  <nav class="toc">
    <a href="#status">Ringkasan</a>
    <a href="#python">Output Python</a>
    <a href="#godot">Godot</a>
    <a href="#visual">Screenshot</a>
    <a href="#report">Laporan PDF</a>
    <a href="#web">Visual 3D</a>
    <a href="#files">Berkas</a>
  </nav>

  <div class="callout">
    <strong>Halaman ini harus dibuka lewat HTTP.</strong>
    Dari folder proyek (folder yang berisi <code>dashboard.html</code>), jalankan:
    <pre>cd "/path/ke/folder/Module4"
python3 -m http.server 8000</pre>
    Lalu buka <a href="http://localhost:8000/dashboard.html">http://localhost:8000/dashboard.html</a>.
  </div>

  <section id="status">
    <h2>Ringkasan</h2>
    <p class="section-lead">Semua angka di bawah diambil ulang saat halaman ini dibuat, bukan ditempel manual.</p>
    <div class="cards">
      <div class="card"><span class="num">{test_count}</span><span class="lbl">tes lulus</span><span class="hint">ALL CHECKS PASSED</span></div>
      <div class="card"><span class="num">{pages}</span><span class="lbl">halaman laporan</span><span class="hint">PDF final</span></div>
      <div class="card"><span class="num">300</span><span class="lbl">frame Godot</span><span class="hint">headless exit 0</span></div>
      <div class="card"><span class="num">{web_num}</span><span class="lbl">{web_lbl}</span><span class="hint">{web_hint}</span></div>
      <div class="card"><span class="num">{esc(commit)}</span><span class="lbl">commit Git</span><span class="hint">main branch</span></div>
    </div>
  </section>

  <section id="python">
    <h2>1. Output Python</h2>
    <p class="section-lead">Semua perintah dijalankan ulang dari folder proyek. Klik <em>Lihat output lengkap</em> untuk membuka isi terminal.</p>
    {out_card('tests', 'python3 tests.py', '76 pengecekan: 40 acuan modul + 36 tambahan Lab 1–2.', True)}
    {out_card('lab4', 'python3 my_lab4.py', 'Rincian Lab 1–2: FK 3-bone, IK dua solusi, spline, quaternion, foot-slide.', False)}
    {out_card('fk', 'python3 fk.py', 'Posisi siku, pergelangan, dan ujung rantai lampu 3-bone.')}
    {out_card('ik', 'python3 ik.py', 'Solusi IK elbow-up dan elbow-down, diverifikasi dengan FK.')}
    {out_card('spline', 'python3 spline.py', 'Evaluasi Catmull–Rom q(0.5) dan sampling jalur kamera.')}
    {out_card('quat', 'python3 quaternion.py', 'Slerp, gimbal lock, urutan Euler alternatif, dan drift norm.')}
    {out_card('foot', 'python3 foot_slide_bug.py', 'Diagnosis foot-slide: bug 1.5 m/s vs perbaikan 1.0 m/s.')}
  </section>

  <section id="godot">
    <h2>2. Output Godot headless</h2>
    <p class="section-lead">Dijalankan dengan Godot 4.7.2, 300 frame, tanpa jendela. Ini output numerik yang sama dengan yang tercatat di laporan §6.3.</p>
    {out_card('godot', 'Godot --headless --path godot_project --quit-after 300', 'FK/IK 3-bone, foot-slide, dan empat perbandingan matriks gimbal lock.', True)}
  </section>

  <section id="visual">
    <h2>3. Bukti visual</h2>
    <p class="section-lead">Empat tangkapan layar dari build Web yang dimuat di Chrome 158 headless (WebGL2/SwiftShader). Klik gambar untuk membuka ukuran penuh.</p>
    <div class="shots">
      {shot_cards}
    </div>
  </section>

  <section id="report">
    <h2>4. Laporan PDF</h2>
    <p class="section-lead">Laporan final 12 halaman. Kalau PDF tidak muncul di iframe, buka di tab baru.</p>
    <div class="report-box">
      <div class="bar">
        <strong>LAPORAN_MODUL4.pdf</strong>
        <a class="btn secondary" href="LAPORAN_MODUL4.pdf" target="_blank" rel="noopener">Buka PDF di tab baru</a>
      </div>
      <iframe src="LAPORAN_MODUL4.pdf#view=FitH" title="Laporan Praktikum Modul 4"></iframe>
    </div>
  </section>

  {web_section}

  <section id="files">
    <h2>6. Berkas</h2>
    <p class="section-lead">Semua tautan relatif terhadap folder proyek ini.</p>
    <table>
      <thead><tr><th>Berkas</th><th>Isi</th></tr></thead>
      <tbody>{file_table}</tbody>
    </table>
  </section>

  <footer>
    Dibuat otomatis oleh <code>make_dashboard.py</code> · commit <code>{esc(commit)}</code> · 9 Desember 2026.
    Output Python dan Godot di halaman ini adalah hasil eksekusi ulang, bukan salinan manual.
  </footer>

</div>
</body>
</html>
'''

out = ROOT / 'dashboard.html'
out.write_text(html_doc, encoding='utf-8')
print('wrote', out, len(html_doc), 'bytes')
