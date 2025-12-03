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

## Getting Started

Create a Personal Access Token (PAT) in Profile  → Preferences → Access Tokens with at least the following permissions: read_repository and write_repository.

On your local project dir run:

```bash
git clone https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git
```

When prompted, write your user and password is the PAT created.


#### Virtual Environment

1. Create virtual env with
```bash
python -m venv scorecard-sc-env
```

If ypu get the message below while trying to create venv, create it in a C:\Users\u1216\OneDrive - Groupe Crédit Agricole dir.
"Error: [WinError 1260] This program is blocked by group policy. For more information, contact your system administrator"


2. Activate venv
```bash
.\Scripts\Activate
```

or

```bash
cd "C:\Users\u1216\OneDrive - Groupe Crédit Agricole\venvs\scorecard-sc-env312"
.\Scripts\Activate
cd "C:\Users\u1216\projects\scorecard-sc"
```

3. Install requirements
```bash
pip install -r requirements.txt
```

#### Use Virtual Environment on notebooks

Install kernelspec scorecard-sc-env in virtual environment

Virtual Env must be deactivated. If already deactivated, skip this step.
```bash
Deactivate
```

```bash
python -m ipykernel install --user --name=scorecard-sc-env --display-name "scorecard-sc env"
```

Open notebook and click on the selected kernel on the top right and then click on change kernel to 'scorecard-sc-env'


#### Scorecard Tools Package

To install scorecard_tools (internal package) run:

<b>Option 1:</b>
1. Create a folder pip in C:\Users\<user>\AppData\Roaming and create a pip.ini file in C:\Users\<user>\AppData\Roaming\pip with the following text:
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

<b>Option 2: Install gitlab version</b>
1. Run install command
```bash
pip install --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git
```

2. If you need to update scorecard_tools run:
```bash
pip install --upgrade --force-reinstall --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git
```


<b>Option 3: Install local version</b>
```bash
pip install ../scorecard-tools/dist/scorecard_tools-0.1.0-py3-none-any.whl
```


## Test predict
```python 
python -m dev.test_predict
```

## Clean notebooks before pushing code to gitlab

```python 
python -m scorecard_tools.clean_notebooks
```