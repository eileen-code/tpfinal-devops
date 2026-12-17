# Dragon — projet du TP final

Un petit script Python qui affiche un **dragon** qui parle, avec la bibliothèque `cowsay`.

```text
  _____________
| Bonjour 3iL |
  =============
             \
              \
               \
                \
                                      / \  //\
                       |\___/|      /   \//  \\
                       /0  0  \__  /    //  | \ \
                      ...
```

## Les fichiers

```text
.
├── dragon.py               # le script
├── tests/test_dragon.py    # 7 tests pytest
├── conftest.py             # permet à pytest de trouver dragon.py
├── requirements.txt        # dépendance du script : cowsay
├── requirements-dev.txt    # dépendances de test : pytest, pytest-cov
├── Dockerfile              # image qui lance dragon.py
└── .gitignore
```

## Lancer le script en local

```bash
pip install -r requirements.txt
python dragon.py Bonjour 3iL
python dragon.py              # sans texte : « Bonjour 3iL ! »
```

## Lancer les tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest                                                  # les tests
pytest --junitxml=test-results.xml                      # + rapport junit
pytest --cov=dragon --cov-report=term --cov-fail-under=90   # + couverture (90 % minimum)
```

Résultat attendu : `7 passed`, couverture d'environ 93 %.

## Avec Docker

```bash
docker build -t dragon .
docker run dragon                    # « Bonjour 3iL ! »
docker run dragon "Pipeline OK"      # le texte est passé en argument
```

## Le travail demandé

Le code ne change pas. Vous ajoutez seulement :

- `.gitlab-ci.yml` : le pipeline du schéma (6 stages, 8 jobs) ;
- `terraform/main.tf` : le provider local, qui crée `deploiement.txt`.

Les consignes détaillées sont dans le support du TP final.
