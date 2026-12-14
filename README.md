# Inscriptions and rabbinic sources

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25211271.svg)](https://doi.org/10.5281/zenodo.25211271)

*Deutsch: [README.de.md](README.de.md)*

Which passages from Mishnah, Tosefta, Talmud, Midrash, the Bible, Josephus, Philo and Qumran do the editions of Jewish
inscriptions and papyri themselves cite, and for which inscription? This dataset records **2,623 citations** at
**634 inscriptions, papyri and introductions** (508 of them rabbinic: Mishnah 144, Bavli 120, Yerushalmi 89, Tosefta 74,
Midrash 64, others 17). Each citation keeps the reference as printed, the page, and a normalized passage
in [Sefaria](https://www.sefaria.org) form (`Mishnah Sukkah 5:5`, `Megillah 26a`, `Jerusalem Talmud Yoma 8:7`).

It was compiled for the [Safran](https://github.com/mitkin89/Safran) library, where it drives the “Inscriptions” tab
and the inscription hints next to each passage.

## Sources

| Corpus | Edition | Entries |
|---|---|---|
| CIIP | H. M. Cotton, W. Ameling et al. (eds.), *Corpus Inscriptionum Iudaeae/Palaestinae* I–VI (De Gruyter 2010–2026) – commentaries and site introductions | 406 |
| IJO | W. Ameling / D. Noy / H. Bloedhorn (eds.), *Inscriptiones Judaicae Orientis* II–III (Mohr Siebeck 2004) | 95 |
| CPJ | V. A. Tcherikover / A. Fuks (eds.), *Corpus Papyrorum Judaicarum* I–III (1957–1964); N. Hacham / T. Ilan (eds.), CPJ IV (2020) | 72 |
| JIGRE | W. Horbury / D. Noy, *Jewish Inscriptions of Graeco-Roman Egypt* (Cambridge 1992) – index of sources | 43 |
| HLE | A. I. Baumgarten et al. (eds.), *Halakhah in Light of Epigraphy* (Göttingen 2011) – per contribution | 14 |
| JIWE | D. Noy, *Jewish Inscriptions of Western Europe* I–II (Cambridge 1993–1995) | 4 |

CIIP has no index of sources: the citations were read from the volumes' text and assigned to the inscription in whose
commentary (or the site introduction in which) they stand; the others come from the editions' indexes or were collected by hand.
Details: [Safran, `app/tools/ciip/README.md`](https://github.com/mitkin89/Safran/blob/main/app/tools/ciip/README.md).

## Files

- `data/inscriptions.json` / `.tsv` – one row per inscription, papyrus or introduction: `id` (e.g. `CIIP 2`, `CPJ IV 9`,
  `CIIP I/1 Einl. Jerusalem` for an introduction), corpus, number, volume, page, site, short title (after the edition's heading),
  coordinates (`lon`, `lat`, where the site could be located), date, topic (German/English, written for Safran), kind of
  connection (`rabbinic parallel`, `name`, `quotation`, `history`, `place`, `priests`, `amulet/curse`, `word`, `motif`),
  personal names, other publications of the same object (`also_published_as`).
- `data/references.json` / `.tsv` – one row per citation: `passage` (Sefaria reference; empty where it could not be
  resolved, e.g. Yerushalmi folio references without chapter), `inscription` (id), `cited_as` (as printed), `page`,
  `source_type` (`rabbinic` or `bible/second temple/other`).
- `data/online-sources.json` – links to digital editions and records of individual inscriptions (IIP, museums, papyri.info …);
  links only.
- `manifest.json` – counts and SHA-256 hashes; `scripts/export.py` – export from Safran.

## What is not included

No inscription texts, translations or commentary from the editions; only bibliographic facts (who cites what where).
Findspot descriptions are left out because they follow the editions' wording.

## License

CC BY 4.0 – see [LICENSE.md](LICENSE.md) and [CITATION.cff](CITATION.cff).
