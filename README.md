#  Serial codes to QR codes

## Requirement

- python >=3.10.9
- python modules in the ./requirements/requirements.txt


## Quick start

```zsh
% cd src
% python genereate_qrcode.py --code example.csv --outdir ./example
```

## How to use

```zsh
% cd src
% python genereate_qrcode.py --code [CSV file of serial codes] --outdir [output directory path]
```


## ToDo

- ピッタリの長方形じゃないとバグる箇所をデバッグ (1 or 2はみ出るとバグる)
- 文字位置の自動あわせ

