# 🎬 Bollywood Mood Sorter

**[Live demo](https://bollywood-mood-sorter.streamlit.app)**

Which prompt is best at sorting Bollywood songs into chill, hype or sad?
This project tests different prompts on 30 songs and scores them automatically.

![App screenshot](screenshot.png)

## Results

| Prompt | Score |
|---|---|
| A_basic | 29/30 |
| B_detailed | 26/30 |
| C_fixed | 29/30 |

## What I learned
- Adding more detail to a prompt made it worse, not better.
- B's rule "hype = makes you want to move" pushed upbeat chill songs
  like Ilahi and Senorita into hype.
- Some labels are subjective, such as Humdard.

## Run it yourself
1. `git clone <your repo url>`
2. `python -m venv venv` then `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. Create `.env` with `GEMINI_API_KEY=your_key`
5. `python evaluate.py` or `streamlit run app.py`

## Files
- `test_cases.json` - 30 songs with my labels
- `prompts.py` - the prompts being tested
- `evaluate.py` - runs the scoring
- `app.py` - Streamlit demo