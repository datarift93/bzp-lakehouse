# Dziennik decyzji

## 001. Databricks łączy się z GitHubem przez GitHub App

Data: 2026-12-19

Używam Databricks GitHub App zamiast tokenu PAT.
Nie muszę przechowywać tokenu,
a dostęp obejmuje tylko to jedno repo.

## 002 – Notebooki w formacie Source (.sql / .py)

Data: 2026-12-20

Notebooki Databricks trzymamy w repo w formacie Source
zamiast .ipynb. Format .ipynb to JSON z metadanymi
(3 komórki SQL = 100 linii), co zaśmieca PR-y i historię
oraz utrudnia rozwiązywanie konfliktów. Source to zwykły
plik tekstowy: w PR widać tylko kod. Domyślny format
ustawiony w Settings → Developer.