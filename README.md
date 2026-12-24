# PRODUCT WARS 2026( product breakdown)
Premium smartphone intelligence, India. Research cutoff and access date: 2026-12-25.
iPhone 18 Pro Max · Galaxy S26 Ultra · Pixel 11 Pro XL · vivo X300 Ultra

**Status:** complete first version. See limitations in reports/report.md.

## Layout
    data/raw/         sourced facts (never edited by code)
    data/processed/   analysis outputs
    docs/             methodology, data dictionary
    src/              loading, validation, scoring
    dashboard/        Streamlit app and pages
    reports/          research report
    tests/

## Run
    pip install -r requirements.txt
    python src/validate.py
    python src/scoring.py
    streamlit run dashboard/app.py
