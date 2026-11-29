# Conjuga — Spanish verb flashcards

An iPhone-friendly web app for practising conjugations of the 100 most common Spanish verbs.
No typing: read the card, say the answer in your head, tap to flip, then mark **Again** or **Got it**.

**Front of the card:** the verb in Spanish and English, the tense, the person (yo, tú, él…) and a short English example sentence.
**Back of the card:** the conjugated form, the same sentence in Spanish with the verb underlined, and the full tense table.

- 8 tenses: present, preterite, imperfect, future, conditional, present perfect, present subjunctive, imperfect subjunctive
- Choose the top 25, 50 or 100 verbs; vosotros on or off
- Daily practice of 10 cards: cards you miss come back until you get them right, then the day is complete (with a streak counter and an optional "Practice 10 more")
- Tap the card to flip; tap "Got it" / "Again" or swipe right / left
- A card counts as learned when you get it right on the first try (missed cards come back first on later days); when every card in your deck (top 25, 50 or 100) is learned, the deck starts again
- Progress stays on your phone
- Works offline once installed

## Put it on your iPhone

1. In GitHub, go to **Settings → Pages**, choose **Deploy from a branch**, pick this branch and the `/ (root)` folder, and save.
2. Open the Pages URL in **Safari** on your iPhone.
3. Tap **Share → Add to Home Screen**. It opens full screen like a normal app.

## Editing the verbs

- `tools/verbs.txt` lists the verbs, their English meaning and the example sentence parts.
- `python3 tools/build_data.py` regenerates `verbs.js` (conjugations come from the [verbecc](https://pypi.org/project/verbecc/) library: `pip install verbecc`).
- `python3 tools/build_site.py` rebuilds `index.html` from `src/app.html` and `verbs.js`.
