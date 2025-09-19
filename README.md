# AI CoPilot for Self-Healing CI/CD – Streamlit Cloud Demo

This version is ready to deploy to **Streamlit Cloud**.

---

## 🚀 How to Deploy

1. Create a GitHub repo and upload these files.
2. Go to [Streamlit Cloud](https://share.streamlit.io) → create an app → link the repo.
3. Set the main file as `app/app.py`.

The demo works fully offline (with a sample log), so no Jenkins setup is required.

---

## Flow
- Fetch failing log (sample provided)
- AI explains error (heuristic)
- AI suggests a fix
- Auto-heal applies the fix and shows a simulated success log

---

This is designed for hackathon presentation. Judges can click through and see the flow instantly.
