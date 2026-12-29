import streamlit as st
from PIL import Image, ImageDraw
import io

# ==========================================================
# 🎀 DAFTAR KARTU RAHASIA UNTUK MASING-MASING ORANG
# (Setiap orang punya tema warna, lagu background, & isi beda!)
# ==========================================================
NAMA_PENGIRIM = "Aica"

DAFTAR_KARTU = {
    "Kamiella": {
        "nama": "Kamiella",
        "julukan": "My Strawberry Matcha 🍓🍵",
        "tema": "strawberry",  # Pilihan tema: strawberry, lavender, lemon, sky
        "lagu_judul": "Soft Lofi Study & Chill ☕",
        "lagu_url": "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3?filename=lofi-study-112191.mp3",
        "surat": (
            "Hai miel! Makasih banget ya udah selalu jadi tempat paling nyaman buat cerita apa pun—"
            "dari hal paling penting sampai hal paling receh yang nggak jelas. Dunia rasanya jauh lebih ringan "
            "dan seru kalau ada kamu! Semoga hari-harimu selalu manis kayak strawberry milk dan dompetmu selalu aman buat jajan ✨"
        ),
        "rahasia": (
            "semangat terus ngelapraknyaa, sering-sering minum dan jangan lupa makannn"
            "Liburan ini kita wajib jajan matcha & foto-foto gemas, no wacana club! 🧸💖"
        ),
        "kutipan_png": "Thank you for being my favorite human, snack partner, and safe place every single day!"
    },
    "Dijjeu": {
        "nama": "Diezz",
        "julukan": "My Sweet Lavender Soulmate 🦋💜",
        "tema": "lavender",
        "lagu_judul": "Dreamy Pastel Piano 🎹✨",
        "lagu_url": "https://cdn.pixabay.com/download/audio/2022/03/15/audio_c8c8a73467.mp3?filename=relaxing-145038.mp3",
        "surat": (
            "Hai dijjeu gemass maba telkomm! Cuma mau ngingetin kalau kamu itu keren banget dan aku selalu bangga sama "
            "semua hal yang lagi kamu usahain sekarang. Jangan suka begadang dan jangan overthinking terus ya! "
            "Kalau capek, istirahat dulu—ingat selalu ada aku yang siap dengerin cerita kamu kapan aja 🌙💜"
        ),
        "rahasia": (
            "Catatan rahasia buat dijjeu: jangan lupa istirahatt, semnagat di teknikk, HIDUP TEKNIK🧁✨"
        ),
        "kutipan_png": "Keep shining, keep smiling, and remember that you are deeply appreciated!"
    },
    "liliess": {
        "nama": "dayliest",
        "julukan": "My Favorite Cloud Buddy ☁️🩵",
        "tema": "sky",
        "lagu_judul": "Breezy Afternoon Acoustic 🌤️🎶",
        "lagu_url": "https://cdn.pixabay.com/download/audio/2022/10/25/audio_946b0939c8.mp3?filename=acoustic-motivation-11290.mp3",
        "surat": (
            "Hai lilies! Makasih banyak ya udah udh mau jadi my temen di sma, semangat terus kuliahnyaa"
            "May your days always be filled with good things that make you smile!"
        ),
        "rahasia": (
            "Pesan rahasia: jangan lupa jaga kesehatan di tengah kesibukanmu ya! "
            "Kapan-kapan kita wajib nongkrong santai sambil ngopi dan cerita panjang lebar ☕🩵"
        ),
        "kutipan_png": "Wishing you endless good vibes, smooth days, and all the happiness you deserve!"
    },
    "putri": {
        "nama": "Putri",
        "julukan": "My Sunshine Lemon Pie 🍋🌼",
        "tema": "lemon",
        "lagu_judul": "Sunny Morning Ukulele 🌼🎵",
        "lagu_url": "https://cdn.pixabay.com/download/audio/2022/01/18/audio_d0a13f69d2.mp3?filename=ukulele-trip-version-60s-9893.mp3",
        "surat": (
            "Hai Putri gemas! Kehadiranmu itu beneran kayak sinar matahari pagi yang bikin suasana langsung ceria. "
            "Makasih udah selalu bawa energi positif dan ketawa renyah di setiap kita ketemu. "
            "Tetap jadi Putri yang manis, ceria, dan selalu nyebarin kebahagiaan ke sekitar ya! 🌼💛"
        ),
        "rahasia": (
            "Kejutan kecil buat Putri: kamu resmi dinobatkan sebagai pembawa mood terbaik abad ini! "
            "Jangan pernah berubah ya, ayo segera jadwalkan hangout seru kita berikutnya 🍋🎀"
        ),
        "kutipan_png": "You bring sunshine and sweetest laughter everywhere you go. Stay cute forever!"
    }
}

# Palet Warna Kiyowo Elegan per Tema
PALET_TEMA = {
    "strawberry": {
        "bg": "radial-gradient(circle at top, #FFF0F5 0%, #FFE4EC 50%, #FFF8FA 100%)",
        "card": "#FFFCFD",
        "border": "#F497B6",
        "shadow": "#F8C8D8",
        "title": "#D84374",
        "sub": "#9C5A70",
        "badge_bg": "#FFE5EE",
        "badge_txt": "#B83360",
        "btn": "linear-gradient(90deg, #F472B6, #FB7185)",
        "btn_border": "#BE185D",
        "png_bg": "#FFE6EE",
        "png_accent": "#D84374"
    },
    "lavender": {
        "bg": "radial-gradient(circle at top, #F5F3FF 0%, #EDE9FE 50%, #FAF5FF 100%)",
        "card": "#FEFCFF",
        "border": "#C4B5FD",
        "shadow": "#DDD6FE",
        "title": "#7C3AED",
        "sub": "#6D5A8C",
        "badge_bg": "#EDE9FE",
        "badge_txt": "#5B21B6",
        "btn": "linear-gradient(90deg, #A78BFA, #C084FC)",
        "btn_border": "#5B21B6",
        "png_bg": "#EDE9FE",
        "png_accent": "#7C3AED"
    },
    "sky": {
        "bg": "radial-gradient(circle at top, #F0F9FF 0%, #E0F2FE 50%, #F8FAFC 100%)",
        "card": "#FCFEFF",
        "border": "#7DD3FC",
        "shadow": "#BAE6FD",
        "title": "#0284C7",
        "sub": "#4B6B82",
        "badge_bg": "#E0F2FE",
        "badge_txt": "#0369A1",
        "btn": "linear-gradient(90deg, #38BDF8, #60A5FA)",
        "btn_border": "#0369A1",
        "png_bg": "#E0F2FE",
        "png_accent": "#0284C7"
    },
    "lemon": {
        "bg": "radial-gradient(circle at top, #FEFCE8 0%, #FEF3C7 50%, #FFFBEB 100%)",
        "card": "#FFFFFC",
        "border": "#FCD34D",
        "shadow": "#FDE68A",
        "title": "#D97706",
        "sub": "#85643B",
        "badge_bg": "#FEF3C7",
        "badge_txt": "#B45309",
        "btn": "linear-gradient(90deg, #FBBF24, #F59E0B)",
        "btn_border": "#B45309",
        "png_bg": "#FEF3C7",
        "png_accent": "#D97706"
    }
}
# ==========================================================

st.set_page_config(
    page_title="A Little Kiyowo Secret Card 💌✨",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

query_params = st.query_params
DAFTAR_KARTU_LOWER = {k.lower(): v for k, v in DAFTAR_KARTU.items()}
DAFTAR_KARTU_LOWER = {k.lower(): v for k, v in DAFTAR_KARTU_LOWER.items()}
kode_penerima = query_params.get("untuk", "").strip().lower()

if "amplop_terbuka" not in st.session_state:
    st.session_state.amplop_terbuka = False
if "rahasia_terbuka" not in st.session_state:
    st.session_state.rahasia_terbuka = False

# Pilih tema aktif (default strawberry jika di halaman depan)
tema_key = DAFTAR_KARTU_LOWER[kode_penerima]["tema"] if kode_penerima in DAFTAR_KARTU else "strawberry"
t = PALET_TEMA[tema_key]

# CSS Kiyowo Elegan Dinamis sesuai Tema Orang
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Quicksand:wght@500;600;700&display=swap');

    .stApp {{
        background: {t['bg']};
        color: #3F3340;
        font-family: 'Quicksand', sans-serif;
    }}

    [data-testid="stSidebar"], [data-testid="collapsedControl"] {{display: none !important;}}
    #MainMenu, footer, header {{visibility: hidden;}}

    .kiyowo-title {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 3.1rem;
        font-weight: 700;
        color: {t['title']};
        text-align: center;
        margin-bottom: 0px;
        letter-spacing: 0.5px;
    }}

    .kiyowo-sub {{
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        text-align: center;
        color: {t['sub']};
        font-size: 1.2rem;
        margin-bottom: 24px;
    }}

    .cute-card {{
        background-color: {t['card']};
        border: 2.5px solid {t['border']};
        border-radius: 28px;
        padding: 30px 26px;
        margin-bottom: 20px;
        box-shadow: 7px 7px 0px {t['shadow']};
    }}

    .cute-badge {{
        display: inline-block;
        background-color: {t['badge_bg']};
        color: {t['badge_txt']};
        padding: 5px 16px;
        border-radius: 99px;
        font-size: 0.85rem;
        font-weight: 700;
        margin-bottom: 12px;
    }}

    .letter-heading {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.9rem;
        font-weight: 700;
        color: {t['title']};
        margin-bottom: 12px;
    }}

    .letter-content {{
        font-size: 1.04rem;
        line-height: 1.8;
        color: #4A3B4C;
    }}

    .secret-pop {{
        background-color: {t['badge_bg']};
        border: 2px dashed {t['border']};
        border-radius: 20px;
        padding: 20px;
        margin-top: 12px;
        text-align: center;
        color: {t['badge_txt']};
        font-weight: 600;
        line-height: 1.65;
    }}

    .stButton > button {{
        background: {t['btn']};
        color: white;
        border-radius: 99px;
        border: 2px solid {t['btn_border']};
        padding: 10px 26px;
        font-family: 'Quicksand', sans-serif;
        font-weight: 700;
        font-size: 1rem;
        box-shadow: 4px 4px 0px {t['btn_border']};
        transition: transform 0.1s ease;
    }}
    .stButton > button:hover {{
        opacity: 0.92;
        color: white;
        transform: translateY(-2px);
    }}
</style>
""", unsafe_allow_html=True)

# Fungsi Gambar Kartu PNG Kiyowo Elegan
def buat_kartu_png(penerima, pengirim, julukan, kutipan, warna_bg, warna_aksen):
    w, h = 600, 780
    img = Image.new("RGB", (w, h), warna_bg)
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle([30, 30, w - 30, h - 30], radius=34, fill="#FFFFFF", outline=warna_aksen, width=4)
    draw.rounded_rectangle([48, 48, w - 48, h - 48], radius=24, outline=warna_bg, width=3)

    draw.rounded_rectangle([140, 20, 460, 58], radius=19, fill=warna_aksen)
    draw.text((195, 32), "A LITTLE SECRET NOTE", fill="#FFFFFF")

    draw.text((75, 100), f"Dear {penerima},", fill=warna_aksen)
    draw.text((75, 132), julukan, fill="#7A687F")
    draw.line([(75, 168), (w - 75, 168)], fill=warna_bg, width=3)

    kata_list = kutipan.split()
    baris, curr = [], ""
    for k in kata_list:
        if len(curr + k) < 42:
            curr += k + " "
        else:
            baris.append(curr.strip())
            curr = k + " "
    if curr:
        baris.append(curr.strip())

    y_pos = 215
    for b in baris[:8]:
        draw.text((75, y_pos), b, fill="#4A3B4C")
        y_pos += 38

    draw.rounded_rectangle([75, 585, w - 75, 645], radius=20, fill=warna_bg)
    draw.text((170, 608), "MADE WITH LOVE  •  JUST FOR YOU", fill=warna_aksen)

    draw.text((75, 685), f"With love, {pengirim}", fill=warna_aksen)

    return img

# --- HALAMAN DEPAN (JIKA LINK BELUM PAKAI ?untuk=nama) ---
if not kode_penerima or kode_penerima not in DAFTAR_KARTU_LOWER:
    st.markdown("<div class='kiyowo-title'>🔒 Secret Note ✨</div>", unsafe_allow_html=True)
    st.markdown("<div class='kiyowo-sub'>halaman pribadi & rahasia</div>", unsafe_allow_html=True)
    st.markdown("<div class='cute-card' style='text-align:center;padding:48px 24px;'><div style='font-size:3.8rem;margin-bottom:10px;'>🧸🔒💌</div><div class='letter-heading'>Ups! Kartu Ini Terkunci</div><p style='color:#6B5870;'>Halaman ini hanya bisa dibuka menggunakan <b>tautan pribadi</b> yang dikirimkan khusus untukmu yaa ✨</p></div>", unsafe_allow_html=True)
else:
    data = DAFTAR_KARTU_LOWER[kode_penerima]
    nama = data["nama"]

    st.markdown(f"<div class='kiyowo-title'>🎀 For {nama} ✨</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='kiyowo-sub'>{data['julukan']}</div>", unsafe_allow_html=True)

    # Pemutar Lagu Background Khusus Orang Tersebut
    st.markdown("<div class='cute-card' style='padding: 18px 24px;'>", unsafe_allow_html=True)
    st.markdown(f"<div class='cute-badge'>🎧 LAGU SPESIAL BUAT {nama.upper()} • {data['lagu_judul']}</div>", unsafe_allow_html=True)
    st.audio(data["lagu_url"], )
    st.markdown("</div>", unsafe_allow_html=True)

    if not st.session_state.amplop_terbuka:
        st.markdown(f"""
        <div class='cute-card' style='text-align: center; padding: 48px 24px;'>
            <div style='font-size: 4rem; margin-bottom: 10px;'>🧸💌🌸</div>
            <div class='letter-heading'>Ada Kartu Rahasia Lucu Buat {nama}!</div>
            <p style='color: #6B5870;'>Putar lagunya di atas dulu, terus klik tombol di bawah buat buka suratnya yaa!</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("✨ Buka Kartu Rahasia Sekarang", use_container_width=True):
            st.session_state.amplop_terbuka = True
            st.balloons()
            st.rerun()
    else:
        # 1. Surat Utama
        st.markdown(f"""
        <div class='cute-card'>
            <div class='cute-badge'>🌸 SPECIAL NOTE FOR YOU</div>
            <div class='letter-heading'>Dearest {nama}, 💖</div>
            <div class='letter-content'>{data['surat']}</div>
            <div style='font-family:"Cormorant Garamond", serif; font-style:italic; font-size:1.4rem; font-weight:700; color:{t['title']}; text-align:right; margin-top:20px;'>
                Always cheering for you,<br>{NAMA_PENGIRIM} 🧸✨
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 2. Pesan Rahasia Ekstra
        st.markdown("<div class='cute-card'>", unsafe_allow_html=True)
        st.markdown("<div class='cute-badge'>🤫 SECRET P.S.</div>", unsafe_allow_html=True)
        st.write("**Ada satu pesan rahasia lagi di balik tombol ini...**")

        if not st.session_state.rahasia_terbuka:
            if st.button("👀 Klik Buat Intip Pesan Rahasia", use_container_width=True):
                st.session_state.rahasia_terbuka = True
                st.rerun()
        else:
            st.markdown(f"""
            <div class='secret-pop'>
                <div style='font-size:1.7rem; margin-bottom:6px;'>🎀✨</div>
                “{data['rahasia']}”
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # 3. Simpan Kartu PNG
        st.markdown("<div class='cute-card'>", unsafe_allow_html=True)
        st.markdown("<div class='cute-badge'>📸 KEEPSAKE CARD</div>", unsafe_allow_html=True)
        st.write("**Simpan kartu lucu ini ke galeri HP-mu:**")

        kartu_png = buat_kartu_png(nama, NAMA_PENGIRIM, data["julukan"], data["kutipan_png"], t["png_bg"], t["png_accent"])
        c1, c2, c3 = st.columns([0.16, 0.68, 0.16])
        with c2:
            st.image(kartu_png, use_container_width=True)
            buf = io.BytesIO()
            kartu_png.save(buf, format="PNG")
            st.download_button(
                label="📥 Simpan Kartu (PNG)",
                data=buf.getvalue(),
                file_name=f"kiyowo_card_{nama.lower()}.png",
                mime="image/png",
                use_container_width=True
            )
        st.markdown("</div>", unsafe_allow_html=True)
