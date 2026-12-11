# Jamaica: case law in git

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Jamaica's case law, which global-law reads at `jamaica/national/caselaw/`.

Judgments of the Supreme Court of Judicature of Jamaica and the Court of Appeal of Jamaica as the courts publish them on their own websites ([supremecourt.gov.jm](https://supremecourt.gov.jm/content/judgments), [courtofappeal.gov.jm](https://www.courtofappeal.gov.jm)), judgments of the Judicial Committee of the Privy Council on appeal from Jamaica (from the Legal Information Portal of Jamaica, [lipj.gov.jm](https://lipj.gov.jm), and [jcpc.uk](https://www.jcpc.uk)), and the other judgments LIPJ holds: one file and one commit per decision, in decision-date order, each commit dated noon America/Jamaica on the day of judgment and credited to the court. Layout: `<court>/<year>/<date>-<case>.md`, each with YAML front matter (court, date, number, url, source).

**What is in it now:** 5,360 decisions (3,096 Supreme Court of Jamaica, 2,151 Court of Appeal of Jamaica, 113 Privy Council), 1964-12-09 to 2026-12-11: 54.2% of the 9,893 the sources publish (6,037 Supreme Court and 3,679 Court of Appeal judgments listed on the courts' websites, 113 Privy Council appeals from Jamaica, 64 other LIPJ records).

The courts' judgments are the text layer of the PDFs on their websites (`Source-pdf:` trailer). No OCR is run here: scanned PDFs without a text layer (3,708 so far, mostly before 2010) are left out for now. Protected matters (children, adoption, family and matrimonial disputes, sexual offences, mental health, asylum) are not published: 730 judgments are left out on that ground. Each commit carries `Court:`, `Decided:`, `In-force:` and `Source:` trailers.
