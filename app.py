import streamlit as st
import random
import time

st.set_page_config(page_title="happy bday dinda", page_icon="🎂", layout="centered")

def typewriter(text: str, speed: float = 0.02):
    box = st.empty()
    out = ""
    for ch in text:
        out += ch
        box.markdown(out)
        time.sleep(speed)

def random_wish():
    wishes = [
        "semoga makin glowing + makin lucky + makin tenang ya 🤍",
        "semoga semua doa baik kamu satu-satu kejadian ✨",
        "semoga tahun ini kamu naik level in every way 😤🔥",
        "semoga hidup kamu dipeluk hal-hal baik terus 🌷",
        "semoga kamu ketemu banyak hal yang bikin kamu excited lagi 😌",
    ]
    return random.choice(wishes)

if "gift_opened" not in st.session_state:
    st.session_state.gift_opened = False
if "love_meter" not in st.session_state:
    st.session_state.love_meter = 70
if "memories" not in st.session_state:
    st.session_state.memories = []

st.title("HAPPIEST BIRTHDAY MY DINDA 🎂💖")
st.caption("made with love using streamlit ✨")

st.divider()

st.subheader("message for you")
typewriter(
    "dinda, happy birthday yaa!!\n\n"
    "semoga tahun ini kamu makin better, makin mantap, dan YES makin YUMMY 😤🔥\n"
    "thank you udah kuat di tahun kemarin, tahun ini harus lebih kuat lagi okieee?\n\n"
    "aku sayang kamu, jangan kebanyakan males-malesan lagii heyyy 😡🤍",
    speed=0.01
)

st.divider()

st.subheader("tap tap for surprises")
c1, c2, c3 = st.columns(3)

with c1:
    if st.button("🎉 confetti", use_container_width=True):
        st.balloons()
        st.success("boom!! confetti mode on 💥")

with c2:
    if st.button("💌 random wish", use_container_width=True):
        st.toast(random_wish(), icon="✨")

with c3:
    if st.button("📸 photobooth vibe", use_container_width=True):
        st.info("pose dulu 📸 (imagine kita photobooth bareng ya)")

st.divider()

st.subheader("love meter 😼")
st.session_state.love_meter = st.slider(
    "seberapa sayang aku ke kamu hari ini",
    0, 100, st.session_state.love_meter
)

if st.session_state.love_meter >= 90:
    st.success("WADUH INI UDAH LEVEL BESTIE SOULMATE 😭💖")
elif st.session_state.love_meter >= 60:
    st.info("high love energy detected 🤍")
else:
    st.warning("eh kok turun 😡 naikin lagi")

st.divider()

st.subheader("open your gift 🎁")
st.write("klik tombol di bawah yaa, tapi jangan kaget 😤")

if not st.session_state.gift_opened:
    if st.button("🎁 open gift", use_container_width=True):
        st.session_state.gift_opened = True
        st.balloons()
        st.success("GIFT OPENED!!! 💥")
else:
    st.markdown(
        """
        ### 🎀 your gift is…
        **a promise**: aku bakal tetep jadi temen kamu yang ribet tapi sayang 😤  
        **a reminder**: kamu tuh hebat, walau kamu suka ngegas & males-malesan dikit  
        **a wish**: semoga kamu selalu dikelilingi orang yang sayang kamu beneran 🤍
        """
    )
    st.caption("ps: gift fisiknya nyusul, ini gift hati dulu 😌")

st.divider()

st.subheader("mini quiz: do you know me 🤨")
q = st.radio(
    "kalau aku ngambek biasanya aku…",
    ["ngechat panjang", "tiba-tiba diem dulu", "ketawa tapi overthinking", "all of the above"],
    index=3
)

if st.button("check answer", use_container_width=True):
    if q == "all of the above":
        st.success("bener 😭 kamu ngerti aku banget")
    else:
        st.error("salah 😡 try again")

st.divider()

st.subheader("memory wall 🧸")
st.caption("tulis 1 kalimat kenangan / doa buat dinda. nanti muncul jadi list di bawah.")

with st.form("memory_form", clear_on_submit=True):
    memory = st.text_input("tulis di sini", placeholder="contoh: semoga tahun ini kamu lebih happy & tenang 🤍")
    add = st.form_submit_button("add to wall")

if add and memory.strip():
    st.session_state.memories.append(memory.strip())
    st.toast("added 🤍", icon="🧸")

if st.session_state.memories:
    st.write("📌 memory wall:")
    for i, m in enumerate(st.session_state.memories, 1):
        st.write(f"{i}. {m}")
else:
    st.info("belum ada tulisan nih, isi dulu yaa 😼")

st.divider()
st.caption("end of page • happy birthday once again my dinda 💖")
