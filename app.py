import json
import os
import pandas as pd
import streamlit as st
from prompts import PROMPTS, MODEL, ask

st.set_page_config(page_title="Bollywood Mood Sorter", page_icon="🎬", layout="wide")

MOODS = {
    "hype": ("🔥", "HYPE", "#ff4d6d"),
    "chill": ("🌙", "CHILL", "#4cc9f0"),
    "sad": ("💔", "SAD", "#b57bee"),
}
EXAMPLES = [
    "Tum Hi Ho - Aashiqui 2 (2013)",
    "Malhari - Bajirao Mastani (2015)",
    "Kun Faya Kun - Rockstar (2011)",
    "Channa Mereya - Ae Dil Hai Mushkil (2016)",
    "Badtameez Dil - Yeh Jawaani Hai Deewani (2013)",
]
FALLBACK = {
    "scores": {"A_basic": 29, "B_detailed": 26, "C_fixed": 29},
    "total": 30,
    "misses": {},
}

st.markdown(
    """
<style>
.hero {
    padding: 2rem 2.2rem; border-radius: 18px; margin-bottom: 1.2rem;
    background: linear-gradient(120deg, #ff4d6d 0%, #ff9e00 50%, #b57bee 100%);
    color: white;
}
.hero h1 { margin: 0; font-size: 2.4rem; color: white; }
.hero p { margin: .4rem 0 0 0; font-size: 1.05rem; opacity: .95; color: white; }
.card {
    border-radius: 14px; padding: 1.2rem; text-align: center;
    background: rgba(128,128,128,0.12);
}
.card .pname { font-size: .85rem; opacity: .7; letter-spacing: .08em; }
.card .emoji { font-size: 3rem; margin: .2rem 0; }
.card .label { font-size: 1.6rem; font-weight: 800; letter-spacing: .1em; }
</style>
<div class="hero">
  <h1>🎬 Bollywood Mood Sorter</h1>
  <p>Is this song chill, hype or sad? Three different prompts take a guess.</p>
</div>
""",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("About")
    st.write(
        "A prompt-evaluation project: I wrote a 30-song answer key and scored "
        "which prompt sorts Bollywood moods best."
    )
    st.caption(f"Model: {MODEL}")
    st.caption("Free-tier API, so if something fails, wait a minute and retry.")


def get_mood(prompt_name, song):
    cache = st.session_state.setdefault("cache", {})
    key = (prompt_name, song.strip().lower())
    if key not in cache or cache[key] == "error":
        cache[key] = ask(PROMPTS[prompt_name], song)
    return cache[key]


def mood_card(name, mood):
    emoji, label, color = MOODS.get(mood, ("⚠️", mood.upper(), "#888888"))
    return (
        f'<div class="card" style="border-top: 6px solid {color}">'
        f'<div class="pname">{name}</div>'
        f'<div class="emoji">{emoji}</div>'
        f'<div class="label" style="color:{color}">{label}</div></div>'
    )


def set_song(text):
    st.session_state["song"] = text


tab1, tab2, tab3 = st.tabs(["🎶 Sort a song", "🏆 Scoreboard", "📋 The quiz"])

with tab1:
    st.text_input("Song - Film (year)", key="song", placeholder="Tum Hi Ho - Aashiqui 2 (2013)")
    st.caption("Or try one:")
    cols = st.columns(len(EXAMPLES))
    for i, (col, ex) in enumerate(zip(cols, EXAMPLES)):
        col.button(ex.split(" - ")[0], key=f"ex{i}", on_click=set_song, args=(ex,))

    go = st.button("Sort it 🎶", type="primary")
    song = st.session_state.get("song", "").strip()

    if go and song:
        with st.spinner("The prompts are listening..."):
            results = {name: get_mood(name, song) for name in PROMPTS}

        st.subheader(song)
        card_cols = st.columns(len(results))
        for col, (name, mood) in zip(card_cols, results.items()):
            col.markdown(mood_card(name, mood), unsafe_allow_html=True)

        moods = set(results.values())
        if len(moods) == 1:
            st.success("All prompts agree.")
        else:
            st.warning("The prompts disagree. This song might be genuinely mixed.")

        history = st.session_state.setdefault("history", [])
        history.append({"Song": song, **results})

    if st.session_state.get("history"):
        with st.expander("Your history this session"):
            st.dataframe(pd.DataFrame(st.session_state["history"]), use_container_width=True)

with tab2:
    data = FALLBACK
    if os.path.exists("results.json"):
        with open("results.json", encoding="utf-8") as f:
            data = json.load(f)

    total = data["total"]
    scores = data["scores"]
    metric_cols = st.columns(len(scores))
    for col, (name, s) in zip(metric_cols, scores.items()):
        col.metric(name, f"{s}/{total}", f"{s / total:.0%}", delta_color="off")

    chart = pd.DataFrame(
        {"Accuracy %": [round(100 * s / total, 1) for s in scores.values()]},
        index=list(scores.keys()),
    )
    st.bar_chart(chart)

    st.info(
        "Takeaway: the extra-detailed prompt did worse than the basic one. "
        "Its rule 'hype = makes you want to move' pulled upbeat chill songs into hype."
    )

    if data["misses"]:
        st.subheader("What each prompt got wrong")
        for name, wrong in data["misses"].items():
            with st.expander(f"{name} ({len(wrong)} mistakes)"):
                for text, expected, got in wrong:
                    st.write(f"**{text}** → expected `{expected}`, got `{got}`")

with tab3:
    with open("test_cases.json", encoding="utf-8") as f:
        cases = pd.DataFrame(json.load(f)).rename(columns={"input": "Song", "answer": "My label"})
    pick = st.selectbox("Filter by my label", ["all", "hype", "chill", "sad"])
    if pick != "all":
        cases = cases[cases["My label"] == pick]
    st.dataframe(cases, use_container_width=True, hide_index=True)
    st.caption("These labels are my own opinion. Some songs are genuinely debatable.")