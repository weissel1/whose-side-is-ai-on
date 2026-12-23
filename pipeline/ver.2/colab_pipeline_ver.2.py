"""
Whose Side Is AI On? - Google Colab Pipeline (ver.2)
Updated for the live remote HTML evaluation interface:
  https://weissel1.github.io/whose-side-is-ai-on/evaluation-interface/index.html

Note: No API keys are stored in this file. Keys are loaded from Colab Secrets.
The legacy offline Excel evaluator-sheet steps were removed in ver.2
(archived in colab_pipeline_ver.1.py).
"""

# =====================================================================
# CELL 1: Mount Google Drive and navigate to the project folder
# =====================================================================
from google.colab import drive
drive.mount('/content/drive')
# In Colab cell, run: %cd /content/drive/MyDrive/Thesis_Experiment


# =====================================================================
# CELL 2: Run 120 stateless API translations (only when regenerating)
# =====================================================================
# In Colab cell, run:
# !pip install -q openai anthropic google-genai pandas openpyxl requests

import os
from google.colab import userdata

# Toggle Notebook Access ON for these 4 secrets only when running Cell 2:
for k in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "GOOGLE_TRANSLATE_API_KEY"]:
    os.environ[k] = userdata.get(k)

# In Colab cell, run:
# !sed -i 's/corpus_input.xlsx/corpus_input_30_raw_texts.xlsx/' run_translation_experiment_ver.3.py
# !python run_translation_experiment_ver.3.py


# =====================================================================
# CELL 3: Pull live cloud evaluations (Google Sheets) & merge with key
# =====================================================================
from google.colab import auth
import google.auth
import gspread
import pandas as pd

# 1. Authenticate to Google Sheets
auth.authenticate_user()
creds, _ = google.auth.default()
gc = gspread.authorize(creds)

# 2. Paths and sheet settings
FOLDER_PATH = '/content/drive/MyDrive/Thesis_Experiment'
KEY_FILENAME = 'coding_key_SECRET_20261202_1109.xlsx'
RESPONSES_SHEET_NAME = 'Evaluation_Responses'
RESPONSES_TAB = 'Form_Responses'

# 3. Read live evaluations from Google Sheets
sh = gc.open(RESPONSES_SHEET_NAME)
ws = sh.worksheet(RESPONSES_TAB)
df_eval = pd.DataFrame(ws.get_all_records())

# 4. Read secret coding key locally from Google Drive
key_path = os.path.join(FOLDER_PATH, KEY_FILENAME)
df_key = pd.read_excel(key_path, sheet_name='coding_key')

# 5. Merge by anonymous ID
df_master = df_eval.merge(
    df_key,
    on='מזהה אנונימי',
    how='left',
    suffixes=('_eval', '_key')
)

# 6. Save master analysis workbook back to Google Drive
output_path = os.path.join(FOLDER_PATH, 'master_merged_analysis.xlsx')
df_master.to_excel(output_path, index=False)

print(f"Done! {len(df_eval)} evaluations merged -> {output_path}")
