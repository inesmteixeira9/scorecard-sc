# scorecard-sc

The new PL model is based on a single scorecard. As for comparison, the previous model is segmented according to the bank seniority of the clients (Recent: at least one holder with existing exposure in the last 12 months versus Other) and for each of the two groups, a score is built according to the products held by obligors (obligors with auto, household equipment, or short channel). 

## Getting started


To clone, create a Personal Access Token (PAT) in settings / Access Token using role 'developer'.
On your local project dir run:

git clone https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git

When prompted, write your user and password is the PAT created.

To install internal package run:
pip install --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/ee/gitlab-basics/add-file.html#add-a-file-using-the-command-line) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git
git branch -M master
git push -uf origin master
```

## Reinstall scorecard-tools

pip install --upgrade --force-reinstall --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Debug

To see logs from scorecard-tools set DEBUG=True in .env file.

## Usage

import predict

model_response = predict.main(external_id, req_body)

## Test

python test_predict.py