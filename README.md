# IPL Cricket Data Visualization

A beginner-friendly Python project that visualizes IPL match information using Pandas, Matplotlib and Seaborn.

## Project contents
- `dataset/matches.csv` — small sample dataset so the project runs immediately
- `ipl_visualization.py` — script that creates six charts
- `output/` — generated chart images are saved here
- `requirements.txt` — Python dependencies

## Run in VS Code
1. Extract this ZIP file.
2. Open the `IPL_Data_Visualization` folder in VS Code.
3. Open Terminal → New Terminal.
4. (Optional) Create and activate a virtual environment:
   - Windows: `py -m venv .venv`
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
5. Install packages: `pip install -r requirements.txt`
6. Run: `python ipl_visualization.py`

## Charts created
1. Matches by season
2. Top teams by match wins
3. Toss decision analysis
4. Top Player of the Match award winners
5. Top IPL venues
6. Season-wise match trend

## Dataset note
The included CSV is a small sample dataset for learning and testing. For a full historical analysis, replace it with a complete IPL matches CSV that contains these columns:
`season`, `winner`, `toss_decision`, `venue`, `player_of_match`.

Always check the column names in your downloaded dataset before running the script.

## Suggested portfolio insight
After running the charts, write 3–5 observations based on the actual results. Do not treat the sample data as complete IPL statistics.
