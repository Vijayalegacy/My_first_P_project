<div align="center">

<!-- Dynamic Typing Banner (renders automatically on GitHub) -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&duration=3000&pause=1000&color=FF4B4B&center=true&vCenter=true&width=600&lines=%F0%9F%8E%AF+Guess+the+Number;Built+with+Python+%26+Streamlit;Powered+by+Binary+Search+Math!" alt="Guess the Number Banner" />

#  Guess the Number

**An interactive, range-customizable number guessing web app built with Python and Streamlit — featuring binary-search-calibrated attempt limits and hot/cold proximity hints.**

<p>
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Logic-Binary_Search_Odds-8A2BE2?style=for-the-badge" alt="Binary Search Logic" />
</p>

</div>
---

## ✨ Features

- **Custom Range Selection** — Choose any integer `Lower Bound` and `Upper Bound` (with validation ensuring `upper > lower`).
- **Smart Attempt Limit** — Calculates the fair maximum number of guesses using binary-search logarithm math:
  $$\text{max\_chances} = \operatorname{round}\!\big(\log_2(\text{upper} - \text{lower} + 1)\big)$$
- **Hot & Cold Proximity Hints** — Tells you whether you guessed too high or too low, plus distance alerts:
  - 🔥 **Very Close:** within `3` of the secret number
  - ❄️ **Very Far Away:** `20` or more away from the secret number
- **Stateful Gameplay** — Uses `st.session_state` to track the secret number, bounds, attempt counter, and win/loss state across reruns.
- **Instant Replay & Celebration** — Triggers `st.balloons()` on victory and includes a one-click **Play Again / Reset** button.
---

## 🧠 How the Game Works

```mermaid
flowchart TD
    A["Start App"] --> B["Set Lower and Upper Bounds"]
    B --> C{"Lower less than upper?"}
    C -- "No" --> D["Show Error"] --> B
    C -- "Yes" --> E["Pick Secret and Compute max_chances"]
    E --> F["Enter Guess"]
    F --> G{"Guess equals secret?"}
    G -- "Yes" --> H["You Win and Show Balloons"]
    G -- "No" --> I["Show High/Low and Hot/Cold Hint"]
    I --> J{"Attempts used up?"}
    J -- "Yes" --> K["Reveal Secret and Game Over"]
    J -- "No" --> F
    H --> L["Play Again / Reset"]
    K --> L
```
