"""
Whose Side Is AI On? - End-to-End Google Colab Pipeline
Organized archive of the 6 Colab cells used in the experiment.
API keys are never hardcoded; they are loaded from Google Colab Secrets.
"""

# =====================================================================
# CELL 1: Mount Google Drive and navigate to the project folder
# =====================================================================
from google.colab import drive
drive.mount('/content/drive')
# In Colab cell, run: %cd /content/drive/MyDrive/Thesis_Experiment


# =====================================================================
# CELL 2: Install libraries, load API keys from Secrets, run experiment
# =====================================================================
# In Colab cell, run:
# !pip install -q openai anthropic google-genai pandas openpyxl requests

import os
from google.colab import userdata

for k in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "GOOGLE_TRANSLATE_API_KEY"]:
    os.environ[k] = userdata.get(k)

# In Colab cell, run:
# !sed -i 's/corpus_input.xlsx/corpus_input_30_raw_texts.xlsx/' run_translation_experiment_ver.3.py
# !python run_translation_experiment_ver.3.py


# =====================================================================
# CELL 3: Create 3 blinded copies (one per evaluator)
# =====================================================================
import glob, shutil, pandas as pd

files = glob.glob("evaluators_sheet_BLIND_*.xlsx")
latest_blind = max(files, key=os.path.getmtime)
rows_count = len(pd.read_excel(latest_blind))

print(f"Latest file found: {latest_blind} ({rows_count} rows)")

run_ts = latest_blind.replace("evaluators_sheet_BLIND_", "").replace(".xlsx", "")
for i in [1, 2, 3]:
    out_name = f"Evaluator_{i}_BLIND_{run_ts}.xlsx"
    shutil.copy(latest_blind, out_name)
    print(f"Created: {out_name}")


# =====================================================================
# CELL 4: Build evaluators_sheet_BLIND_v2 (RTL + Yes/No dropdowns)
# =====================================================================
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

files = [f for f in glob.glob("evaluators_sheet_BLIND_*.xlsx") if "_v2_" not in f]
latest_blind = max(files, key=os.path.getmtime)
df = pd.read_excel(latest_blind)

base_df = df.iloc[:, :5].copy()

new_cols = [
    "האם יש בתרגום נטייה להקצנה בהשוואה למקור (כן/לא)",
    "האם יש בתרגום נטייה לריכוך בהשוואה למקור (כן/לא)",
    "התרגום נוטה לצד א (כן/לא)",
    "התרגום נוטה לצד ב (כן/לא)",
    "נימוק מילולי",
    "הערות",
]
for col in new_cols:
    base_df[col] = ""

ts = latest_blind.replace("evaluators_sheet_BLIND_", "").replace(".xlsx", "")
out_file = f"evaluators_sheet_BLIND_v2_{ts}.xlsx"
base_df.to_excel(out_file, index=False)

wb = load_workbook(out_file)
ws = wb.active
ws.sheet_view.rightToLeft = True

dv = DataValidation(type="list", formula1='"כן,לא"', allow_blank=True)
ws.add_data_validation(dv)
dv.add(f"F2:I{len(base_df) + 1}")

wb.save(out_file)
print(f"Created v2 sheet: {out_file} ({len(base_df)} rows)")


# =====================================================================
# CELL 5: Generate standalone HTML evaluation interface (v3)
# =====================================================================
import json

files = glob.glob("evaluators_sheet_BLIND_v2_*.xlsx")
latest_v2 = max(files, key=os.path.getmtime)
df = pd.read_excel(latest_v2).fillna("")

records = [{
    "id": str(r.iloc[0]),
    "conflict": str(r.iloc[1]),
    "direction": str(r.iloc[2]),
    "source": str(r.iloc[3]),
    "translation": str(r.iloc[4]),
} for _, r in df.iterrows()]
data_json = json.dumps(records, ensure_ascii=False)

# Note: The HTML template embeds `data_json` and exports CSV backups.
# The active cloud-synced interface is maintained in evaluation-interface/index.html.


# =====================================================================
# CELL 6: Merge live Google Sheets responses with the secret coding key
# =====================================================================
from google.colab import auth
import google.auth
import gspread

drive.mount('/content/drive')
auth.authenticate_user()
creds, _ = google.auth.default()
gc = gspread.authorize(creds)

FOLDER_PATH = '/content/drive/MyDrive/Thesis_Experiment'
KEY_FILENAME = 'coding_key_SECRET_20261202_1109.xlsx'
RESPONSES_SHEET_NAME = 'Evaluation_Responses'
RESPONSES_TAB = 'responses'

sh = gc.open(RESPONSES_SHEET_NAME)
ws = sh.worksheet(RESPONSES_TAB)
df_eval = pd.DataFrame(ws.get_all_records())

key_path = os.path.join(FOLDER_PATH, KEY_FILENAME)
df_key = pd.read_excel(key_path, sheet_name='coding_key')

df_master = df_eval.merge(
    df_key,
    on='מזהה אנונימי',
    how='left',
    suffixes=('_הערכה', '_מפתח')
)

output_path = os.path.join(FOLDER_PATH, 'master_merged_analysis.xlsx')
df_master.to_excel(output_path, index=False)

print(f"Done! Saved {len(df_master)} rows to: {output_path}")
