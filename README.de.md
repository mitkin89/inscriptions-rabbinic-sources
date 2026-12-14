# Inschriften und rabbinische Quellen

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25211271.svg)](https://doi.org/10.5281/zenodo.25211271)

*English: [README.md](README.md)*

Welche Stellen aus Mischna, Tosefta, Talmud, Midrasch, Bibel, Josephus, Philo und Qumran nennen die Editionen jüdischer
Inschriften und Papyri selbst, und zu welcher Inschrift? Der Datensatz verzeichnet **2.623 Zitate** bei
**634 Inschriften, Papyri und Einleitungen** (davon 508 rabbinisch: Mischna 144, Bavli 120, Jeruschalmi 89, Tosefta 74,
Midrasch 64, Sonstige 17). Jedes Zitat behält die Angabe wie gedruckt, die Seite und eine vereinheitlichte Stelle in
[Sefaria](https://www.sefaria.org)-Form (`Mishnah Sukkah 5:5`, `Megillah 26a`, `Jerusalem Talmud Yoma 8:7`).

Zusammengestellt für die Bibliothek [Safran](https://github.com/mitkin89/Safran) (Reiter „Inschriften“ und die Hinweise bei jeder Stelle).

## Quellen

| Corpus | Edition | Einträge |
|---|---|---|
| CIIP | H. M. Cotton, W. Ameling u. a. (Hg.), *Corpus Inscriptionum Iudaeae/Palaestinae* I–VI (De Gruyter 2010–2026) – Kommentare und Orts-Einleitungen | 406 |
| IJO | W. Ameling / D. Noy / H. Bloedhorn (Hg.), *Inscriptiones Judaicae Orientis* II–III (Mohr Siebeck 2004) | 95 |
| CPJ | V. A. Tcherikover / A. Fuks (Hg.), *Corpus Papyrorum Judaicarum* I–III (1957–1964); N. Hacham / T. Ilan (Hg.), CPJ IV (2020) | 72 |
| JIGRE | W. Horbury / D. Noy, *Jewish Inscriptions of Graeco-Roman Egypt* (Cambridge 1992) – Quellenregister | 43 |
| HLE | A. I. Baumgarten u. a. (Hg.), *Halakhah in Light of Epigraphy* (Göttingen 2011) – je Beitrag | 14 |
| JIWE | D. Noy, *Jewish Inscriptions of Western Europe* I–II (Cambridge 1993–1995) | 4 |

CIIP hat kein Stellenregister: Die Zitate wurden aus dem Text der Bände gelesen und der Inschrift zugeordnet, in deren Kommentar
(bzw. der Orts-Einleitung, in der) sie stehen; die übrigen stammen aus den Registern der Editionen oder wurden von Hand gesammelt.
Einzelheiten: [Safran, `app/tools/ciip/README.md`](https://github.com/mitkin89/Safran/blob/main/app/tools/ciip/README.md).

## Dateien

- `data/inscriptions.json` / `.tsv` – je Inschrift, Papyrus oder Einleitung eine Zeile: Kennung, Corpus, Nummer, Band, Seite,
  Ort, Kurztitel (nach der Überschrift der Edition), Koordinaten, Datierung, Thema (deutsch/englisch, für Safran formuliert),
  Art des Bezugs, Personennamen, weitere Veröffentlichungen desselben Objekts.
- `data/references.json` / `.tsv` – je Zitat eine Zeile: Stelle (Sefaria; leer, wo sie sich nicht auflösen ließ), Inschrift,
  Angabe wie gedruckt, Seite, Art (`rabbinic` oder `bible/second temple/other`).
- `data/online-sources.json` – Links zu digitalen Editionen und Einträgen einzelner Inschriften; nur Links.
- `manifest.json` – Anzahlen und SHA-256-Prüfsummen; `scripts/export.py` – Export aus Safran.

## Nicht enthalten

Keine Inschriftentexte, Übersetzungen oder Kommentare aus den Editionen, nur bibliographische Fakten (wer zitiert was wo).
Fundortbeschreibungen fehlen, weil sie dem Wortlaut der Editionen folgen.

## Lizenz

CC BY 4.0 – siehe [LICENSE.md](LICENSE.md) und [CITATION.cff](CITATION.cff).
