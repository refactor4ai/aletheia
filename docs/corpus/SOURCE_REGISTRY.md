# Source Registry and Licence Notes

Reviewed for this package on 2026-11-09. URLs and upstream terms can change; verify at acquisition time.

## 1. World English Bible Updated (WEBU)

- Landing page: https://ebible.org/details.php?id=engwebu
- Download: https://ebible.org/engwebu/engwebu_usfm.zip
- Format: USFM ZIP
- Scope: standard 66-book Protestant canon
- Rights: public domain dedication by eBible.org
- Attribution: not required by copyright, but recommended: World English Bible, eBible.org.
- Trademark note: "World English Bible" is a trademark. If the actual text is changed, do not call the altered text World English Bible.
- Why selected: clear reuse rights and structured USFM suitable for verse-level ingestion.

Alternative:
- WEB Updated plain text chapter files: https://ebible.org/engwebu/engwebu_readaloud.zip
- WEB Updated USFX: https://ebible.org/engwebu/engwebu_usfx.zip
- WEB Classic (uses Yahweh and includes Deuterocanon/Apocrypha): https://ebible.org/details.php?id=eng-web

## 2. Open Scriptures Hebrew Bible (OSHB)

- Repository: https://github.com/openscriptures/morphhb
- Project page: https://hb.openscriptures.org/
- Format: OSIS XML, repository/release archive
- Base text: Westminster Leningrad Codex, public domain
- Lemmas and morphology: CC BY 4.0
- Required attribution for annotated data: "Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb"
- Preserve Hebrew Unicode, vowel points, cantillation, word IDs, lemma IDs and morphology codes.
- Do not label all OSHB components simply "public domain"; annotations have separate CC BY 4.0 terms.

## 3. SBL Greek New Testament (SBLGNT)

- Official download page: https://www.sblgnt.com/download/
- SBL overview: https://www.sbl-site.org/resources/digital-texts/sbl-greek-new-testament/
- Source repository linked by official download page: https://github.com/LogosBible/SBLGNT
- Format: XML and text source; also SWORD and PDF distribution options.
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Attribution: SBL Greek New Testament, edited by Michael W. Holmes; Society of Biblical Literature and Logos Bible Software; link to https://www.sblgnt.com/.
- Preserve edition identity and textual readings; do not present as Nestle-Aland/UBS or as a manuscript transcription.

## 4. STEPBible Data

- Repository: https://github.com/STEPBible/STEPBible-Data
- Licence: repository README states CC BY 4.0 for STEPBible Data; credit "STEP Bible" linked to https://www.STEPBible.org.
- Format: UTF-8 tab-separated text, OSIS/SWORD modules, lexicons, morphology codes and other datasets.
- Useful collections: TAHOT, TAGNT, TBESH, TBESG, TFLSJ, TIPNR, TVTMS and morphology codes.
- Important: repository contains datasets that refer to or annotate copyrighted translations (e.g. ESV tagged data). Do not assume the underlying copyrighted translation text is included under the same reuse permission. Inspect dataset-specific README/metadata and do not redistribute an ESV text without permission.
- Some datasets are in-progress or have distinct upstream dependencies. Preserve per-file provenance and licence notes.

## 5. CrossWire / SWORD as a discovery channel

- Module documentation: https://crosswire.org/sword/develop/swordmodule/
- Module submission and copyright guidance: https://wiki.crosswire.org/Module_Submission
- OSIS Bible guidance: https://wiki.crosswire.org/OSIS_Bibles
- Use only modules whose individual `DistributionLicense`, `TextSource`, and `About` metadata are clear. SWORD is a container/ecosystem, not a blanket licence.

## Acquisition decision
Use WEBU as the first English reading text; OSHB for Hebrew OT; SBLGNT for Greek NT; STEPBible for linguistic enrichment. Add Septuagint, Vulgate, Syriac, Dead Sea Scrolls and other textual witnesses only after a source-specific rights review.
