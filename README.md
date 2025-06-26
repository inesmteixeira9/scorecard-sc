# Scorecard-sc

The new PL model is based on a single scorecard. As for comparison, the previous model is segmented according to the bank seniority of the clients (Recent: at least one holder with existing exposure in the last 12 months versus Other) and for each of the two groups, a score is built according to the products held by obligors (obligors with auto, household equipment, or short channel). 

## Project Structure

```bash
scorecard-sc/
├── .env
├── predict.py          
├── 📁 models/
│    ├── numx_final_model_catboost.pkl
│    └── set_final_model_catboost_calibrated.sav
├── 📁 dev
│    ├── 📁 notebooks
│    ├── test_predict.py   
│    ├── config.json
│    └── clean_notebooks.py    # Run before pushing to avoid output cells in git
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting started

Create a Personal Access Token (PAT) in Profile  → Preferences → Access Tokens with at least the following permissions: read_repository and write_repository.

On your local project dir run:

```bash
git clone https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git
```

When prompted, write your user and password is the PAT created.


To install scorecard_tools (internal package) run:

<b>Option 1:</b>
1. Create a pip.ini file in C:\Users\u1216\AppData\Roaming\pip with the following text:
```text
[global]
index = https://nexus.devtools.awsdomain.crb/repository/pypi-repos/pypi
index-url = https://nexus.devtools.awsdomain.crb/repository/pypi-repos/simple
trusted-host = nexus.devtools.awsdomain.crb
```

2. Run install command
```bash
pip install scorecard_tools
```

<b>Option 2:</b>
1. Run install command
```bash
pip install --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git
```

2. If you need to update scorecard_tools run:
```
pip install --upgrade --force-reinstall --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git
```

## Debug

To see logs from scorecard-tools set DEBUG=True in .env file.


## Test

```python
python -m dev.test_predict
```