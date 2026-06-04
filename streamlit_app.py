import streamlit as st
import random
import json
from datetime import datetime

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Klinik Edukasi Kewarganegaraan",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── GLOBAL CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&family=DM+Mono&display=swap');

:root {
    --navy:    #0D1B2A;
    --ink:     #1A2B3C;
    --gold:    #E8A820;
    --gold2:   #F5C842;
    --cream:   #FDF6E3;
    --muted:   #6B7C8E;
    --red:     #C0392B;
    --green:   #1E8A4C;
    --blue:    #1A5F9E;
    --card-bg: #F7F2E8;
    --border:  #D4C89A;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--cream);
    color: var(--navy);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--navy) !important;
    border-right: 3px solid var(--gold);
}
section[data-testid="stSidebar"] * {
    color: var(--cream) !important;
}
section[data-testid="stSidebar"] .stRadio label {
    font-size: 0.95rem;
    padding: 6px 0;
    cursor: pointer;
    transition: color 0.2s;
}
section[data-testid="stSidebar"] .stRadio label:hover {
    color: var(--gold) !important;
}

/* Hero Banner */
.hero-banner {
    background: linear-gradient(135deg, var(--navy) 60%, #1A4060 100%);
    border-radius: 16px;
    padding: 48px 40px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
    border: 2px solid var(--gold);
}
.hero-banner::before {
    content: "⚖";
    position: absolute;
    right: 40px; top: 20px;
    font-size: 120px;
    opacity: 0.07;
    line-height: 1;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    font-weight: 900;
    color: var(--cream);
    line-height: 1.15;
    margin: 0 0 10px 0;
}
.hero-subtitle {
    font-size: 1.1rem;
    color: var(--gold);
    font-weight: 500;
    letter-spacing: 0.04em;
    margin-bottom: 6px;
}
.hero-desc {
    font-size: 0.97rem;
    color: #A8B8C8;
    max-width: 600px;
    line-height: 1.7;
}
.gold-tag {
    display: inline-block;
    background: var(--gold);
    color: var(--navy);
    font-weight: 700;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 16px;
}

/* Stat cards */
.stat-row { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }
.stat-card {
    flex: 1; min-width: 150px;
    background: var(--card-bg);
    border: 1.5px solid var(--border);
    border-radius: 12px;
    padding: 20px 18px;
    text-align: center;
    transition: box-shadow 0.2s;
}
.stat-card:hover { box-shadow: 0 6px 24px rgba(0,0,0,0.10); }
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 900;
    color: var(--gold);
    line-height: 1;
}
.stat-label { font-size: 0.8rem; color: var(--muted); margin-top: 4px; font-weight: 500; }

/* Section headings */
.section-head {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--navy);
    border-left: 5px solid var(--gold);
    padding-left: 14px;
    margin: 28px 0 16px 0;
}

/* Quiz card */
.quiz-card {
    background: var(--card-bg);
    border: 1.5px solid var(--border);
    border-radius: 14px;
    padding: 28px 28px 20px;
    margin-bottom: 20px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
.quiz-question {
    font-family: 'Playfair Display', serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--navy);
    margin-bottom: 16px;
    line-height: 1.5;
}
.quiz-num {
    font-size: 0.75rem;
    color: var(--muted);
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

/* Alert boxes */
.alert-correct {
    background: #E8F8EF; border-left: 5px solid var(--green);
    border-radius: 8px; padding: 14px 18px; margin-top: 10px;
    color: var(--green); font-weight: 600;
}
.alert-wrong {
    background: #FDE8E6; border-left: 5px solid var(--red);
    border-radius: 8px; padding: 14px 18px; margin-top: 10px;
    color: var(--red); font-weight: 600;
}
.alert-info {
    background: #E8F0FB; border-left: 5px solid var(--blue);
    border-radius: 8px; padding: 14px 18px; margin-top: 10px;
    color: var(--blue); font-weight: 500; font-size: 0.93rem;
}

/* Scenario card */
.scenario-box {
    background: var(--navy);
    color: var(--cream);
    border-radius: 14px;
    padding: 24px 26px;
    margin-bottom: 18px;
    border: 2px solid var(--gold);
}
.scenario-title { font-family: 'Playfair Display', serif; font-size: 1.1rem; color: var(--gold); margin-bottom: 10px; }
.scenario-body { font-size: 0.97rem; line-height: 1.75; }

/* Law article card */
.law-card {
    background: var(--card-bg);
    border: 1.5px solid var(--border);
    border-radius: 12px;
    padding: 20px 22px;
    margin-bottom: 14px;
    transition: box-shadow 0.2s;
}
.law-card:hover { box-shadow: 0 4px 18px rgba(0,0,0,0.10); }
.law-pasal { font-size: 0.75rem; color: var(--muted); font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; }
.law-title { font-family: 'Playfair Display', serif; font-size: 1.1rem; font-weight: 700; color: var(--navy); margin: 4px 0 8px; }
.law-body { font-size: 0.93rem; color: #3A4A5A; line-height: 1.7; }
.law-tag {
    display: inline-block;
    background: var(--navy); color: var(--gold);
    font-size: 0.7rem; font-weight: 700;
    padding: 3px 10px; border-radius: 20px; margin-top: 8px;
    letter-spacing: 0.08em;
}

/* Progress bar override */
div.stProgress > div > div > div { background: var(--gold) !important; }

/* Button overrides */
.stButton > button {
    background: var(--navy) !important;
    color: var(--cream) !important;
    border: 2px solid var(--gold) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.04em;
    padding: 8px 22px !important;
    transition: background 0.2s !important;
}
.stButton > button:hover {
    background: var(--gold) !important;
    color: var(--navy) !important;
}

/* Footer */
.footer {
    text-align: center;
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 48px;
    padding-top: 20px;
    border-top: 1.5px solid var(--border);
}

/* Expander */
details summary { font-weight: 600 !important; }

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─── DATA ─────────────────────────────────────────────────────────────────────

QUIZ_DATA = [
    {
        "question": "Seorang siswa memukul temannya di sekolah hingga terluka. Berdasarkan hukum Indonesia, tindakan tersebut dapat dijerat dengan…",
        "options": [
            "Hanya sanksi tata tertib sekolah",
            "Pasal penganiayaan KUHP, meskipun pelakunya masih pelajar",
            "Tidak ada sanksi karena terjadi di lingkungan sekolah",
            "Hanya teguran lisan dari guru",
        ],
        "answer": 1,
        "explanation": "Pasal 351 KUHP mengatur tindak pidana penganiayaan. Meskipun pelaku masih pelajar (di bawah umur), tindakan ini tetap dapat diproses hukum melalui Sistem Peradilan Pidana Anak (SPPA) berdasarkan UU No. 11 Tahun 2012.",
    },
    {
        "question": "Apa yang dimaksud dengan 'kenakalan remaja' dalam konteks hukum Indonesia?",
        "options": [
            "Perilaku yang hanya melanggar aturan keluarga",
            "Tindakan anak/remaja yang melanggar norma hukum dan sosial yang berlaku",
            "Hanya tindakan kriminal berat seperti pembunuhan",
            "Setiap perilaku yang tidak disukai orang tua",
        ],
        "answer": 1,
        "explanation": "Kenakalan remaja secara hukum mencakup tindakan yang melanggar peraturan hukum, norma sosial, dan tata tertib — mulai dari membolos, tawuran, hingga tindak pidana. Diatur dalam UU No. 11 Tahun 2012 tentang Sistem Peradilan Pidana Anak.",
    },
    {
        "question": "Jika seorang remaja berusia 14 tahun terlibat tawuran dan melukai orang lain, siapakah yang bertanggung jawab secara hukum?",
        "options": [
            "Tidak ada yang bertanggung jawab karena masih anak-anak",
            "Hanya sekolah tempat remaja tersebut belajar",
            "Remaja itu sendiri dan orang tua/wali dapat turut bertanggung jawab",
            "Hanya teman-temannya yang ikut tawuran",
        ],
        "answer": 2,
        "explanation": "UU SPPA mengatur bahwa anak yang berkonflik dengan hukum tetap diproses, namun dengan pendekatan restoratif. Orang tua/wali juga memiliki tanggung jawab dalam pengawasan anak. Sanksi disesuaikan dengan usia dan kondisi anak.",
    },
    {
        "question": "Seorang siswa membolos dan ketahuan berada di kafe saat jam pelajaran. Konsekuensi hukum yang bisa terjadi adalah…",
        "options": [
            "Tidak ada konsekuensi hukum, hanya sanksi sekolah",
            "Langsung dipenjara karena membolos",
            "Orang tua dapat dimintai pertanggung jawaban, dan siswa bisa diarahkan ke program pembinaan",
            "Siswa dikeluarkan otomatis dari sekolah",
        ],
        "answer": 2,
        "explanation": "Membolos memang bukan tindak pidana langsung, namun orang tua/wali memiliki kewajiban memastikan anaknya mengikuti wajib belajar (UU No. 20 Tahun 2003). Pelanggaran berulang dapat berujung pada program pembinaan melalui dinas pendidikan atau lembaga terkait.",
    },
    {
        "question": "Apa hak seorang siswa yang menjadi korban bullying di sekolah?",
        "options": [
            "Tidak ada hak khusus karena bullying dianggap hal biasa",
            "Hanya hak untuk melapor ke guru kelas",
            "Hak atas perlindungan, mendapat pendampingan, dan pelaku dapat diproses hukum",
            "Hak untuk membalas dengan cara yang sama",
        ],
        "answer": 2,
        "explanation": "UU No. 35 Tahun 2014 tentang Perlindungan Anak menjamin setiap anak bebas dari kekerasan dan mendapat perlindungan. Korban bullying berhak mendapat pendampingan psikologis, perlindungan dari sekolah, dan pelaku dapat dijerat hukum sesuai perbuatannya.",
    },
    {
        "question": "Dalam kasus tawuran pelajar, peran mediasi seperti yang dilakukan Kapolres Pematangsiantar termasuk dalam pendekatan…",
        "options": [
            "Represif — menghukum seberat-beratnya",
            "Restoratif — memulihkan hubungan dan mencegah pengulangan",
            "Preventif — mencegah sebelum terjadi",
            "Permisif — membiarkan tanpa sanksi",
        ],
        "answer": 1,
        "explanation": "Mediasi adalah bentuk pendekatan restoratif justice (keadilan restoratif), yang bertujuan memulihkan hubungan antara pihak yang berkonflik dan mencegah pengulangan. Pendekatan ini diutamakan untuk anak/remaja sesuai amanat UU SPPA.",
    },
    {
        "question": "Konten media sosial yang menyebarkan video tawuran dengan tujuan 'pamer' dapat dikaitkan dengan pelanggaran…",
        "options": [
            "Tidak ada pelanggaran, karena hanya berbagi informasi",
            "UU ITE tentang konten yang memprovokasi atau mengandung kekerasan",
            "Hanya pelanggaran tata krama media sosial",
            "Hukum internasional tentang privasi",
        ],
        "answer": 1,
        "explanation": "UU No. 11 Tahun 2008 jo. UU No. 19 Tahun 2016 tentang ITE mengatur larangan menyebarkan konten yang mengandung muatan kekerasan, memprovokasi, atau menimbulkan rasa kebencian. Remaja pun bisa terkena dampak hukum dari aktivitas media sosialnya.",
    },
    {
        "question": "Seorang siswa diminta membayar 'uang keamanan' oleh kakak kelas. Tindakan kakak kelas tersebut termasuk…",
        "options": [
            "Tradisi sekolah yang wajar dan legal",
            "Hak senior yang diakui adat sekolah",
            "Pemerasan yang dapat dijerat Pasal 368 KUHP",
            "Hanya pelanggaran tata tertib sekolah",
        ],
        "answer": 2,
        "explanation": "Pemerasan diatur dalam Pasal 368 KUHP dengan ancaman hukuman penjara. Meskipun terjadi di sekolah dan pelakunya masih pelajar, tindakan ini tetap merupakan tindak pidana yang dapat diproses melalui jalur hukum dengan pendekatan SPPA.",
    },
]

SCENARIOS = [
    {
        "judul": "Skenario 1: Tawuran Sepulang Sekolah",
        "cerita": """Riko (14 tahun) dan sekelompok temannya dari SMP A berencana 'menantang' siswa SMP B di Taman Bunga setelah jam pulang sekolah. Riko awalnya tidak mau ikut, tapi diancam akan dianggap pengecut oleh teman-temannya. Akhirnya dia ikut dan terlibat dalam pemukulan. Satu siswa SMP B mengalami luka di kepala dan harus dirawat di rumah sakit.""",
        "pertanyaan": "Apa konsekuensi hukum yang dihadapi Riko meski ia awalnya tidak ingin ikut?",
        "pilihan": [
            "Riko bebas karena terpaksa ikut karena ancaman teman",
            "Riko tetap bisa dimintai pertanggungjawaban karena turut serta dalam tindak kekerasan",
            "Riko hanya kena sanksi sekolah karena masih di bawah umur",
            "Hanya pelaku yang memukul langsung yang bertanggung jawab",
        ],
        "jawaban": 1,
        "pelajaran": "Dalam hukum pidana, 'turut serta' (deelneming) diatur Pasal 55 KUHP. Siapapun yang turut serta dalam tindak pidana, meski tidak melakukan secara langsung, tetap dapat dimintai pertanggungjawaban. Tekanan teman bukan alasan pembenar yang sah di mata hukum.",
        "tips": [
            "Katakan TIDAK dengan tegas pada ajakan tawuran",
            "Segera tinggalkan lokasi dan laporkan ke guru atau orang tua",
            "Ingat: 1 detik ikut-ikutan bisa berakibat proses hukum berbulan-bulan",
            "Keberanian sejati adalah menolak tekanan negatif",
        ],
    },
    {
        "judul": "Skenario 2: Bullying Online",
        "cerita": """Sani (13 tahun) membuat grup WhatsApp khusus untuk mempermalukan Dewi, teman sekelasnya. Di grup tersebut, Sani dan teman-teman menyebarkan foto Dewi yang diedit dengan tulisan-tulisan menghina dan mengajak orang lain untuk mengolok-olok Dewi. Dalam seminggu, Dewi menjadi bahan tertawaan satu angkatan dan menolak masuk sekolah karena trauma.""",
        "pertanyaan": "Apa pelanggaran hukum yang dilakukan Sani?",
        "pilihan": [
            "Tidak ada pelanggaran, hanya bercanda di dunia maya",
            "Hanya pelanggaran tata tertib sekolah",
            "Melanggar UU ITE dan UU Perlindungan Anak terkait kekerasan psikologis",
            "Hanya melanggar etika, bukan hukum",
        ],
        "jawaban": 2,
        "pelajaran": "Cyberbullying adalah bentuk kekerasan nyata. UU ITE Pasal 27 ayat (3) melarang distribusi konten yang bersifat penghinaan/pencemaran nama baik. UU Perlindungan Anak juga melarang setiap bentuk kekerasan terhadap anak, termasuk kekerasan psikologis via digital.",
        "tips": [
            "Screenshot sebagai bukti jika mengalami cyberbullying",
            "Laporkan ke guru BK, orang tua, atau langsung ke Komnas Anak",
            "Jangan reply atau terlibat — block dan report akun pelaku",
            "Dukungan teman sebaya sangat penting bagi korban",
        ],
    },
    {
        "judul": "Skenario 3: Pemerasan oleh Senior",
        "cerita": """Budi (12 tahun), siswa baru SMP, setiap hari diminta menyerahkan uang jajannya oleh Andi (15 tahun), kakak kelas yang ditakuti. Andi mengancam akan 'menghajar' Budi jika tidak menurut. Budi takut melapor karena khawatir situasinya malah semakin buruk. Orang tuanya baru mengetahui setelah Budi tidak mau makan siang selama dua minggu.""",
        "pertanyaan": "Langkah terbaik yang harus diambil Budi dan orang tuanya adalah?",
        "pilihan": [
            "Diam saja dan mengikuti permintaan Andi agar aman",
            "Membalas dengan cara yang sama agar Andi kapok",
            "Melapor ke guru, kepala sekolah, dan bila perlu ke polisi dengan bukti yang ada",
            "Pindah sekolah tanpa melaporkan kejadian",
        ],
        "jawaban": 2,
        "pelajaran": "Pemerasan adalah tindak pidana (Pasal 368 KUHP). Korban dan keluarga berhak melapor ke pihak sekolah dan kepolisian. Diam hanya memberi ruang pelaku untuk terus beraksi. Pelaporan dapat dilakukan melalui jalur Sistem Peradilan Pidana Anak yang bersifat restoratif dan melindungi korban.",
        "tips": [
            "Selalu ceritakan ke orang tua jika mengalami intimidasi",
            "Catat tanggal, waktu, dan saksi setiap kejadian",
            "Sekolah wajib memberikan perlindungan kepada pelapor",
            "Melapor bukan pengecut — itu tindakan berani dan benar",
        ],
    },
]

HUKUM_REFS = [
    {
        "pasal": "KUHP Pasal 351",
        "judul": "Tindak Pidana Penganiayaan",
        "isi": "Barang siapa menganiaya diancam dengan pidana penjara paling lama dua tahun delapan bulan atau denda. Jika perbuatan mengakibatkan luka berat, pidana penjara paling lama 5 tahun.",
        "relevansi": "Tawuran & Kekerasan Fisik",
    },
    {
        "pasal": "UU No. 11 Tahun 2012 (SPPA)",
        "judul": "Sistem Peradilan Pidana Anak",
        "isi": "Anak yang berkonflik dengan hukum usia 12–18 tahun wajib diproses melalui pendekatan keadilan restoratif. Mengutamakan pemulihan dan rehabilitasi, bukan pembalasan.",
        "relevansi": "Anak & Remaja Pelaku",
    },
    {
        "pasal": "UU No. 35 Tahun 2014 (Perlindungan Anak)",
        "judul": "Hak Anak atas Perlindungan dari Kekerasan",
        "isi": "Setiap anak berhak mendapat perlindungan dari kekerasan fisik, psikis, dan seksual. Negara, pemerintah, orang tua, keluarga, dan masyarakat berkewajiban memberikan perlindungan.",
        "relevansi": "Perlindungan Korban",
    },
    {
        "pasal": "UU No. 19 Tahun 2016 (UU ITE)",
        "judul": "Larangan Konten Kekerasan & Penghinaan Digital",
        "isi": "Dilarang mendistribusikan konten yang memuat kekerasan, penghinaan, atau pencemaran nama baik melalui media elektronik. Ancaman pidana hingga 6 tahun penjara atau denda Rp 1 miliar.",
        "relevansi": "Cyberbullying & Media Sosial",
    },
    {
        "pasal": "UU No. 20 Tahun 2003 (Sisdiknas)",
        "judul": "Kewajiban Wajib Belajar",
        "isi": "Setiap warga negara yang berusia 6–15 tahun wajib mengikuti pendidikan dasar. Orang tua/wali berkewajiban memberikan kesempatan kepada anaknya untuk memperoleh pendidikan.",
        "relevansi": "Membolos & Putus Sekolah",
    },
    {
        "pasal": "KUHP Pasal 368",
        "judul": "Tindak Pidana Pemerasan",
        "isi": "Barangsiapa dengan maksud memaksa seseorang memberikan sesuatu, dengan ancaman kekerasan, diancam pidana penjara paling lama 9 tahun.",
        "relevansi": "Pemerasan & Bullying",
    },
    {
        "pasal": "KUHP Pasal 55",
        "judul": "Turut Serta Melakukan Tindak Pidana",
        "isi": "Dipidana sebagai pelaku: mereka yang melakukan, menyuruh lakukan, dan turut serta melakukan perbuatan. Semua peserta tindak pidana dapat dimintai pertanggungjawaban.",
        "relevansi": "Keterlibatan dalam Tawuran",
    },
]

# ─── SESSION STATE ─────────────────────────────────────────────────────────────
if "quiz_idx" not in st.session_state:
    st.session_state.quiz_idx = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answered" not in st.session_state:
    st.session_state.quiz_answered = False
if "quiz_selected" not in st.session_state:
    st.session_state.quiz_selected = None
if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False
if "scenario_idx" not in st.session_state:
    st.session_state.scenario_idx = 0
if "scenario_answered" not in st.session_state:
    st.session_state.scenario_answered = False
if "scenario_selected" not in st.session_state:
    st.session_state.scenario_selected = None

# ─── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 8px 0 20px;'>
        <div style='font-size:2.5rem; margin-bottom:6px;'>⚖️</div>
        <div style='font-family: Playfair Display, serif; font-size:1.1rem; font-weight:900; color:#E8A820; line-height:1.3;'>
            Klinik Edukasi<br>Kewarganegaraan
        </div>
        <div style='font-size:0.75rem; color:#8A9AAA; margin-top:6px;'>SMP Negeri 9 Pematangsiantar</div>
        <hr style='border-color:#2A3B4C; margin:16px 0;'>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Navigasi",
        ["🏠  Beranda", "📚  Buku Saku Hukum", "🧩  Kuis Sadar Hukum", "🎭  Simulasi Kasus", "📋  Tentang Program"],
        label_visibility="collapsed",
    )

    st.markdown("""
    <div style='margin-top:40px; padding: 14px; background:#1A2B3C; border-radius:10px; border:1px solid #2A3B4C;'>
        <div style='font-size:0.7rem; color:#E8A820; font-weight:700; letter-spacing:0.1em; margin-bottom:8px;'>KONTAK DARURAT</div>
        <div style='font-size:0.8rem; color:#A8B8C8; line-height:1.8;'>
            📞 Komnas Anak: <b style='color:#fff'>021-31901556</b><br>
            📞 KPAI: <b style='color:#fff'>021-3190-1556</b><br>
            📞 Polisi: <b style='color:#fff'>110</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─── PAGES ────────────────────────────────────────────────────────────────────

# ══ BERANDA ══════════════════════════════════════════════════════════════════
if "Beranda" in menu:
    st.markdown("""
    <div class="hero-banner">
        <div class="gold-tag">Program PKM · Unimed 2026</div>
        <div class="hero-title">Klinik Edukasi<br>Kewarganegaraan</div>
        <div class="hero-subtitle">Pemberdayaan Remaja Sadar Hukum</div>
        <div class="hero-desc">
            Media interaktif untuk meningkatkan kesadaran hukum pelajar SMP Negeri 9 Pematangsiantar
            — karena remaja yang paham hukum adalah generasi yang mampu menyelesaikan konflik tanpa kekerasan.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stat cards
    st.markdown('<div class="stat-row">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="stat-card"><div class="stat-num">573</div><div class="stat-label">Kasus kekerasan sekolah 2024 (KPAI)</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-card"><div class="stat-num">+100%</div><div class="stat-label">Lonjakan dalam 1 tahun (2023–2024)</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stat-card"><div class="stat-num">1 : 2</div><div class="stat-label">Anak usia 13–17 pernah alami kekerasan</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="stat-card"><div class="stat-num">37.5%</div><div class="stat-label">Kasus kekerasan terjadi di lingkungan sekolah</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # What this app offers
    st.markdown('<div class="section-head">Apa yang bisa kamu pelajari di sini?</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="law-card" style="border-left: 4px solid #E8A820;">
            <div style="font-size:1.8rem; margin-bottom:10px;">📚</div>
            <div class="law-title">Buku Saku Hukum</div>
            <div class="law-body">Referensi hukum yang relevan untuk pelajar — dari KUHP hingga UU Perlindungan Anak, disajikan dengan bahasa yang mudah dipahami remaja.</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="law-card" style="border-left: 4px solid #1E8A4C;">
            <div style="font-size:1.8rem; margin-bottom:10px;">🧩</div>
            <div class="law-title">Kuis Sadar Hukum</div>
            <div class="law-body">Uji pemahaman hukummu melalui pertanyaan berbasis kasus nyata. Setiap jawaban disertai penjelasan yang mendalam.</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="law-card" style="border-left: 4px solid #1A5F9E;">
            <div style="font-size:1.8rem; margin-bottom:10px;">🎭</div>
            <div class="law-title">Simulasi Kasus</div>
            <div class="law-body">Hadapi skenario nyata tawuran, bullying, dan pemerasan. Ambil keputusan dan pelajari konsekuensi hukumnya secara interaktif.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-info" style="margin-top:24px;">
        💡 <b>Tips Memulai:</b> Gunakan menu di sebelah kiri untuk menjelajahi seluruh fitur. Mulailah dari <b>Buku Saku Hukum</b> untuk membangun pemahaman dasar, lalu uji dirimu di <b>Kuis</b> dan <b>Simulasi Kasus</b>.
    </div>
    """, unsafe_allow_html=True)


# ══ BUKU SAKU HUKUM ═══════════════════════════════════════════════════════════
elif "Buku Saku" in menu:
    st.markdown('<div class="hero-banner" style="padding:32px 36px;"><div class="gold-tag">Referensi Hukum</div><div class="hero-title" style="font-size:2rem;">📚 Buku Saku Hukum untuk Pelajar</div><div class="hero-desc">Kumpulan pasal dan undang-undang yang paling relevan dengan kehidupan pelajar, disajikan dalam bahasa yang mudah dipahami.</div></div>', unsafe_allow_html=True)

    # Filter
    relevansi_list = sorted(set(r["relevansi"] for r in HUKUM_REFS))
    filter_cat = st.selectbox("🔍 Filter berdasarkan topik:", ["Semua Topik"] + relevansi_list)

    filtered = HUKUM_REFS if filter_cat == "Semua Topik" else [r for r in HUKUM_REFS if r["relevansi"] == filter_cat]

    st.markdown(f"<p style='color:var(--muted); font-size:0.88rem; margin-bottom:12px;'>Menampilkan {len(filtered)} referensi hukum</p>", unsafe_allow_html=True)

    for ref in filtered:
        st.markdown(f"""
        <div class="law-card">
            <div class="law-pasal">{ref["pasal"]}</div>
            <div class="law-title">{ref["judul"]}</div>
            <div class="law-body">{ref["isi"]}</div>
            <div><span class="law-tag">⚠ {ref["relevansi"]}</span></div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style='background:var(--navy); border-radius:12px; padding:22px 26px; margin-top:24px; border:1.5px solid var(--gold);'>
        <div style='font-family:Playfair Display,serif; font-size:1.1rem; color:var(--gold); margin-bottom:10px;'>⚖️ Prinsip Dasar yang Perlu Diingat</div>
        <div style='color:#C8D8E8; font-size:0.92rem; line-height:1.85;'>
            <b style='color:#fff;'>1. Tidak tahu hukum bukan alasan</b> — "Ignorantia juris non excusat" berarti ketidaktahuan hukum tidak membebaskan dari tanggung jawab.<br>
            <b style='color:#fff;'>2. Usia tidak melindungi sepenuhnya</b> — Anak di atas 12 tahun dapat diproses hukum melalui SPPA.<br>
            <b style='color:#fff;'>3. Turut serta = turut bertanggung jawab</b> — Hadir dan ikut-ikutan dalam tindak kekerasan bisa menjerat secara hukum.<br>
            <b style='color:#fff;'>4. Dunia digital meninggalkan jejak</b> — Konten yang dikirim, disukai, atau disebarkan bisa menjadi bukti pelanggaran hukum.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══ KUIS ══════════════════════════════════════════════════════════════════════
elif "Kuis" in menu:
    st.markdown('<div class="hero-banner" style="padding:32px 36px;"><div class="gold-tag">Uji Pemahaman</div><div class="hero-title" style="font-size:2rem;">🧩 Kuis Sadar Hukum</div><div class="hero-desc">8 pertanyaan berbasis kasus nyata. Seberapa jauh kamu memahami hak dan kewajibanmu sebagai pelajar?</div></div>', unsafe_allow_html=True)

    total_q = len(QUIZ_DATA)

    if st.session_state.quiz_finished:
        score = st.session_state.quiz_score
        pct = int(score / total_q * 100)

        if pct >= 75:
            grade, color, emoji = "Sangat Baik!", "#1E8A4C", "🏆"
        elif pct >= 50:
            grade, color, emoji = "Cukup Baik", "#E8A820", "👍"
        else:
            grade, color, emoji = "Perlu Belajar Lebih", "#C0392B", "📖"

        st.markdown(f"""
        <div style='background:var(--card-bg); border:2px solid {color}; border-radius:16px; padding:36px; text-align:center; margin-bottom:24px;'>
            <div style='font-size:3.5rem; margin-bottom:12px;'>{emoji}</div>
            <div style='font-family:Playfair Display,serif; font-size:2rem; font-weight:900; color:{color};'>{score}/{total_q} Benar</div>
            <div style='font-size:1.1rem; color:var(--muted); margin-top:6px; font-weight:600;'>{grade} — {pct}% Skor</div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(pct / 100)

        if pct < 75:
            st.markdown('<div class="alert-info">💡 <b>Saran:</b> Pelajari kembali <b>Buku Saku Hukum</b> di menu sebelah, lalu coba kuis ini lagi!</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="alert-correct">✅ Selamat! Kamu sudah memiliki pemahaman hukum yang baik. Coba tantang temanmu!</div>', unsafe_allow_html=True)

        if st.button("🔄 Ulangi Kuis"):
            st.session_state.quiz_idx = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.quiz_selected = None
            st.session_state.quiz_finished = False
            st.rerun()

    else:
        idx = st.session_state.quiz_idx
        q = QUIZ_DATA[idx]

        # Progress
        st.progress((idx) / total_q)
        st.markdown(f"<p style='color:var(--muted); font-size:0.85rem; margin-bottom:16px;'>Pertanyaan {idx+1} dari {total_q}</p>", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="quiz-card">
            <div class="quiz-num">Pertanyaan {idx+1}</div>
            <div class="quiz-question">{q["question"]}</div>
        </div>
        """, unsafe_allow_html=True)

        # Options as radio
        selected = st.radio(
            "Pilih jawaban:",
            q["options"],
            index=None if not st.session_state.quiz_answered else st.session_state.quiz_selected,
            disabled=st.session_state.quiz_answered,
            key=f"q_{idx}",
        )

        if not st.session_state.quiz_answered:
            if st.button("✅ Konfirmasi Jawaban", disabled=(selected is None)):
                st.session_state.quiz_selected = q["options"].index(selected)
                st.session_state.quiz_answered = True
                if st.session_state.quiz_selected == q["answer"]:
                    st.session_state.quiz_score += 1
                st.rerun()
        else:
            sel_idx = st.session_state.quiz_selected
            if sel_idx == q["answer"]:
                st.markdown('<div class="alert-correct">✅ Jawaban Benar! Kamu paham aspek hukum ini.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="alert-wrong">❌ Kurang tepat. Jawaban yang benar: <b>{q["options"][q["answer"]]}</b></div>', unsafe_allow_html=True)

            st.markdown(f'<div class="alert-info">📖 <b>Penjelasan:</b> {q["explanation"]}</div>', unsafe_allow_html=True)

            if idx + 1 < total_q:
                if st.button("Pertanyaan Berikutnya ➡"):
                    st.session_state.quiz_idx += 1
                    st.session_state.quiz_answered = False
                    st.session_state.quiz_selected = None
                    st.rerun()
            else:
                if st.button("🏁 Lihat Hasil Akhir"):
                    st.session_state.quiz_finished = True
                    st.rerun()


# ══ SIMULASI KASUS ════════════════════════════════════════════════════════════
elif "Simulasi" in menu:
    st.markdown('<div class="hero-banner" style="padding:32px 36px;"><div class="gold-tag">Role-Playing Hukum</div><div class="hero-title" style="font-size:2rem;">🎭 Simulasi Kasus Nyata</div><div class="hero-desc">Hadapi dilema yang sering terjadi di sekitarmu. Ambil keputusan, dan pelajari apa konsekuensi hukum dari setiap pilihan.</div></div>', unsafe_allow_html=True)

    s = SCENARIOS[st.session_state.scenario_idx]

    # Scenario selector
    col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
    with col_nav1:
        if st.button("◀ Skenario Sebelumnya", disabled=st.session_state.scenario_idx == 0):
            st.session_state.scenario_idx -= 1
            st.session_state.scenario_answered = False
            st.session_state.scenario_selected = None
            st.rerun()
    with col_nav2:
        st.markdown(f"<p style='text-align:center; color:var(--muted); font-size:0.85rem; margin:0;'>Skenario {st.session_state.scenario_idx+1} dari {len(SCENARIOS)}</p>", unsafe_allow_html=True)
    with col_nav3:
        if st.button("Skenario Berikutnya ▶", disabled=st.session_state.scenario_idx == len(SCENARIOS)-1):
            st.session_state.scenario_idx += 1
            st.session_state.scenario_answered = False
            st.session_state.scenario_selected = None
            st.rerun()

    st.markdown(f"""
    <div class="scenario-box">
        <div class="scenario-title">📌 {s["judul"]}</div>
        <div class="scenario-body">{s["cerita"]}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f'<div class="quiz-question" style="margin:16px 0 12px;">❓ {s["pertanyaan"]}</div>', unsafe_allow_html=True)

    sel = st.radio(
        "Pilihanmu:",
        s["pilihan"],
        index=None if not st.session_state.scenario_answered else st.session_state.scenario_selected,
        disabled=st.session_state.scenario_answered,
        key=f"sc_{st.session_state.scenario_idx}",
    )

    if not st.session_state.scenario_answered:
        if st.button("🎯 Tentukan Pilihan", disabled=(sel is None)):
            st.session_state.scenario_selected = s["pilihan"].index(sel)
            st.session_state.scenario_answered = True
            st.rerun()
    else:
        sel_idx = st.session_state.scenario_selected
        if sel_idx == s["jawaban"]:
            st.markdown('<div class="alert-correct">✅ Pilihan Tepat! Kamu sudah berpikir seperti warga negara yang sadar hukum.</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="alert-wrong">❌ Pilihan Kurang Tepat. Jawaban terbaik: <b>{s["pilihan"][s["jawaban"]]}</b></div>', unsafe_allow_html=True)

        st.markdown(f'<div class="alert-info">⚖️ <b>Analisis Hukum:</b> {s["pelajaran"]}</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-head" style="font-size:1.2rem; margin-top:24px;">💡 Tips Praktis</div>', unsafe_allow_html=True)
        for tip in s["tips"]:
            st.markdown(f"""
            <div style='display:flex; gap:12px; align-items:flex-start; margin-bottom:10px; background:var(--card-bg); border-radius:8px; padding:12px 16px; border:1px solid var(--border);'>
                <span style='color:var(--gold); font-size:1.1rem; flex-shrink:0;'>→</span>
                <span style='font-size:0.93rem; color:var(--ink);'>{tip}</span>
            </div>
            """, unsafe_allow_html=True)


# ══ TENTANG PROGRAM ═══════════════════════════════════════════════════════════
elif "Tentang" in menu:
    st.markdown('<div class="hero-banner" style="padding:32px 36px;"><div class="gold-tag">PKM Unimed 2026</div><div class="hero-title" style="font-size:2rem;">📋 Tentang Program</div><div class="hero-desc">Pengabdian kepada Masyarakat — Pemberdayaan Remaja Sadar Hukum melalui Klinik Edukasi Kewarganegaraan.</div></div>', unsafe_allow_html=True)

    col_a, col_b = st.columns([3, 2])
    with col_a:
        st.markdown("""
        <div class="section-head">Latar Belakang</div>
        <div style='font-size:0.95rem; line-height:1.85; color:#2A3B4A;'>
            Kasus kekerasan di lingkungan pendidikan Indonesia mengalami lonjakan mengkhawatirkan — 
            dari <b>285 kasus pada 2023 menjadi 573 kasus pada 2024</b>, meningkat lebih dari 100% 
            hanya dalam satu tahun (KPAI, 2024). Di Kota Pematangsiantar, tawuran antarpelajar 
            menjadi fenomena yang terpola dan berulang di kawasan Pasar Horas, Taman Bunga, dan 
            sekitarnya.<br><br>
            SMP Negeri 9 Pematangsiantar, sebagai sekolah yang berada di lingkungan dengan 
            kerentanan sosial tinggi, belum memiliki program terstruktur yang memberikan edukasi 
            hukum di luar kurikulum reguler. Program ini hadir sebagai jawaban atas kekosongan tersebut.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-head">Tujuan Program</div>
        """, unsafe_allow_html=True)

        goals = [
            ("1", "Membentuk Klinik Edukasi Kewarganegaraan yang terstruktur dan berkelanjutan"),
            ("2", "Meningkatkan pengetahuan dan kesadaran hukum siswa terkait hak, kewajiban, dan konsekuensi pelanggaran"),
            ("3", "Menghasilkan produk edukasi hukum: SOP Klinik, Buku Saku, dan Media Edukasi"),
            ("4", "Mendorong kolaborasi antara sekolah, keluarga, dan pemangku kepentingan"),
        ]
        for num, goal in goals:
            st.markdown(f"""
            <div style='display:flex; gap:14px; align-items:flex-start; margin-bottom:12px;'>
                <div style='background:var(--gold); color:var(--navy); font-weight:900; font-size:0.85rem;
                    width:28px; height:28px; border-radius:50%; display:flex; align-items:center;
                    justify-content:center; flex-shrink:0;'>{num}</div>
                <div style='font-size:0.93rem; color:#2A3B4A; padding-top:4px; line-height:1.6;'>{goal}</div>
            </div>
            """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="law-card" style="border-top:4px solid var(--gold);">
            <div class="law-pasal">Ketua Pelaksana</div>
            <div class="law-title">Dr. Parlaungan Gabriel Siahaan, S.H., M.Hum</div>
            <div class="law-body">Program Studi Pendidikan Pancasila dan Kewarganegaraan<br>Fakultas Ilmu Sosial<br>Universitas Negeri Medan</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="law-card">
            <div class="law-pasal">Sekolah Mitra</div>
            <div class="law-title">SMP Negeri 9 Pematangsiantar</div>
            <div class="law-body">Kota Pematangsiantar, Sumatera Utara</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="law-card">
            <div class="law-pasal">Durasi</div>
            <div class="law-title">5 Bulan (2026)</div>
            <div class="law-body">4 Tahapan: Asesmen → Pelatihan → Implementasi → Evaluasi</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="law-card">
            <div class="law-pasal">Target</div>
            <div class="law-title">Min. 60 Siswa Terlatih</div>
            <div class="law-body">80% peserta mengalami peningkatan skor pre-test ke post-test</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-head">Tahapan Pelaksanaan</div>
    """, unsafe_allow_html=True)

    tahapan = [
        ("🔍", "Tahap 1: Asesmen & Sosialisasi", "Pemetaan kebutuhan sekolah, survei awal, dan sosialisasi program kepada semua pemangku kepentingan."),
        ("🛠", "Tahap 2: Pelatihan & Pengembangan Produk", "Pelatihan fasilitator (guru PKn & siswa), penyusunan SOP Klinik, Buku Saku Hukum, dan media edukasi digital."),
        ("🚀", "Tahap 3: Implementasi Klinik & Workshop", "Operasionalisasi klinik, workshop sadar hukum dengan metode diskusi, simulasi kasus, dan role-playing."),
        ("📊", "Tahap 4: Evaluasi & Keberlanjutan", "Post-test, FGD, observasi, dan integrasi program dalam rencana kerja sekolah tahun berikutnya."),
    ]
    col1, col2 = st.columns(2)
    for i, (icon, title, desc) in enumerate(tahapan):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f"""
            <div class="law-card" style="border-left:4px solid var(--gold);">
                <div style='font-size:1.6rem; margin-bottom:8px;'>{icon}</div>
                <div class="law-title">{title}</div>
                <div class="law-body">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div style='background:var(--navy); border-radius:12px; padding:22px 26px; margin-top:20px; border:1.5px solid var(--gold); text-align:center;'>
        <div style='font-family:Playfair Display,serif; font-size:1.15rem; color:var(--gold); margin-bottom:10px;'>Misi Kami</div>
        <div style='color:#C8D8E8; font-size:0.97rem; line-height:1.85; font-style:italic;'>
            "Menjadikan sekolah sebagai garis terdepan pencegahan kenakalan pelajar — tempat di mana siswa tidak hanya belajar mata pelajaran, 
            tetapi juga tumbuh menjadi generasi yang sadar hukum, bertanggung jawab, dan mampu menyelesaikan konflik tanpa kekerasan."
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    ⚖️ Klinik Edukasi Kewarganegaraan · SMP Negeri 9 Pematangsiantar<br>
    Program PKM · Prodi PPKn · Fakultas Ilmu Sosial · <b>Universitas Negeri Medan</b> · 2026
</div>
""", unsafe_allow_html=True)
