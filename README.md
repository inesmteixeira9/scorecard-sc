# scorecard-sc

The new PL model is based on a single scorecard. As for comparison, the previous model is segmented according to the bank seniority of the clients (Recent: at least one holder with existing exposure in the last 12 months versus Other) and for each of the two groups, a score is built according to the products held by obligors (obligors with auto, household equipment, or short channel). 

## Project Structure
```bash
scorecard-sc/
├── .env
├── predict.py          
├── test_predict.py   
├── s3_io.py                  
│
├── 📁 models/
│    ├── numx_final_model_catboost.pkl
│    └── set_final_model_catboost_calibrated.sav
│
├── .gitignore
├── requirements.txt
└── README.md

```

## Getting started

To clone, create a Personal Access Token (PAT) in settings / Access Token using role 'developer'.
On your local project dir run:

git clone https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git

When prompted, write your user and password is the PAT created.

To install internal package run:
pip install --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Reinstall scorecard-tools

pip install --upgrade --force-reinstall --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Debug

To see logs from scorecard-tools set DEBUG=True in .env file.

## Usage

import predict

model_response = predict.main(external_id, req_body)

## Test

python test_predict.py