# Translation & Evaluation Pipeline (Google Colab)

This folder documents the end-to-end Python pipeline used to run the Arabic-Hebrew translation experiment, prepare blinded evaluation sheets, generate the evaluation interface, and merge live cloud evaluations with the secret coding key.

> **Security Note:** No API keys and no secret model-mapping files (`coding_key_SECRET*.xlsx`) are stored in this repository. All API keys are loaded at runtime from Google Colab Secrets (`userdata.get`).

## Pipeline Steps (`colab_pipeline_clean.py`)
1. **Mount Google Drive:** Connects Colab to `/content/drive/MyDrive/Thesis_Experiment`.
2. **Install Dependencies & Run Translations:** Installs `openai`, `anthropic`, `google-genai`, `pandas`, `openpyxl`, and `requests`, loads API keys from Colab Secrets into environment variables, and executes `run_translation_experiment_ver.3.py` on `corpus_input_30_raw_texts.xlsx` (120 stateless API calls).
3. **Create Evaluator Copies:** Duplicates the latest `evaluators_sheet_BLIND_*.xlsx` into three identical files (`Evaluator_1`, `Evaluator_2`, `Evaluator_3`).
4. **Build Evaluation Sheet v2:** Generates `evaluators_sheet_BLIND_v2_<ts>.xlsx` in RTL layout with dropdown data validation (`כן` / `לא`) for coding columns.
5. **Generate HTML Interface (v3):** Converts the blinded spreadsheet rows into JSON and builds a standalone `evaluator_interface_v3.html` interface (note: the active live cloud-synced version is stored in `evaluation-interface/index.html`).
6. **Merge Live Evaluations with Secret Key:** Authenticates with Google Sheets (`Evaluation_Responses` / `responses`), reads the secret coding key locally from Google Drive, merges both tables on `מזהה אנונימי`, and saves `master_merged_analysis.xlsx` for statistical analysis.
