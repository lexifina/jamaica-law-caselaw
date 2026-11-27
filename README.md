# Jamaica: case law in git

Judgments of the Judicial Committee of the Privy Council (on appeal from Jamaica), the Court of Appeal of Jamaica and the Supreme Court of Judicature of Jamaica, as the Legal Information Portal of Jamaica ([lipj.gov.jm](https://lipj.gov.jm)) and the courts' own websites ([supremecourt.gov.jm](https://supremecourt.gov.jm/content/judgments), [courtofappeal.gov.jm](https://courtofappeal.gov.jm)) publish them: one file and one commit per decision, dated noon America/Jamaica on the day of judgment printed in the text. Private.

**What is in it now:** 2,609 decisions (81 Privy Council, 2,069 Court of Appeal, 459 Supreme Court), 1960s to 2026, under `privy-council/`, `court-of-appeal/` and `supreme-court/`, by year. LIPJ holds 198 judgments; the rest of those are listed below.

The LIPJ text is the portal's own machine-read text of each judgment, as its API serves it; the courts' judgments are the text layer of the PDFs on their websites, dated on the website's date of delivery (`Neutral-citation:` and `Source-pdf:` trailers). No OCR is run here: the courts' scanned PDFs without a text layer (about 2,000, mostly before 2010) are left out, as are judgments already taken from LIPJ. Each commit carries `Court:`, `Decided:`, `In-force:`, `Lipj-record:` and `Source-pdf:` trailers.

## Left out

Protected matters (children, adoption, family and matrimonial disputes, including parties who share a surname, sexual offences, anonymised parties) are not taken; for the courts' websites this is judged from the title, the neutral citation (`Fam`) and the opening of the judgment text, and about 450 judgments are left out on that ground (not listed here). Also left out: decisions with no day of judgment the reader could find, and the portal's test entries.

- Bernard Pianka et al v The Queeen (record 90318): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Crooks and the AG v Jennifer Ebanks (record 90329): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Dalton Daley et al v The Queen (record 90331): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Eaton baker et al v The Queen (record 90338): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Gardener et al v Edward Lewis (record 90341): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Industrial Chemical Co v Owen Ellis (record 90347): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Honibell et al v Christian Adele (record 90348): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Kevin Williams et al v The Queen (record 90358): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Pratt et al v The AG and Superintendent of Prisons (record 90375): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Wills v Wills (record 90393): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Assets Recovery Agency v Conroy Rose, Kharla Rose and Lola Bennett (record 90611): no judgment day found in the text
- Alexander, Gifton and Alexander, Gardeon (Personal representatives of the Estate of Vincent Alexander, deceased) v Morris Hill Ltd (record 90612): no judgment day found in the text
- Bacchas, Mike and Bacchas, Marcia v Wilkins, Barbara and Kirven, Lloyd Oswald (record 90614): no judgment day found in the text
- Adoption Board (The) v In the Matter of the Children (Adoption Of) Act (record 90615): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Brown, Reginald (Father and near relation of Demory Brown, deceased) et al v Douglas, Balford et al (record 90620): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Brown, Kent v Firearm Licensing Authority (record 90622): no judgment day found in the text
- Debate and Passed in the House of Representatives on October 13, 2021 PArt 1 (record 90625): no judgment day found in the text
- Development Bank of Jamaica Limited v Citrus Development Company Limited (record 90631): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Edmonds, Chila and Desmond Campbell v Mark Small and Earl Pinto et al (record 90632): no judgment day found in the text
- Duncanson, Paul v Sharpe, Derrick and Marva Sharpe (record 90634): no judgment day found in the text
- Francis, Icyline (Estate Trustee of the Estate of Alfred Francis, deceased) v Francis, Jasmine Marie (record 90635): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Gentles, Kathleen (Administratrix of the estate of Waldie Wallensteins Hastings Munroe Gentles v The Commissioner of Lands and The Registrar of Titles (record 90638): no judgment day found in the text
- Fullwood, Winnifred v Curchar, Paulette and The Registrar of Titles et al consolidated with Re the Intestate Estates and Property Charges Act and Winnifred Fullwood (record 90639): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Gordon, Andrew v Radio Jamaica Limited, The Gleaner Company (Media) Limited, Television Jamaica Limited and Jamaica Observer Limited (record 90640): no judgment day found in the text
- Gardener, Deborah v Roberts, Risden, Collette, Permanent Secretary in the Ministry of Labour and Social Security (record 90642): no judgment day found in the text
- McDonald, Sandra Elaine Lilly v McDonald, Carlton (By next friend Robert McDonald) (record 90649): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Palmer, Dinsdale v Caricom Home Builders Company Limited and Evans, Devon (record 90653): no judgment day found in the text
- Pentium Holdings Limited v Morris, Bryan and Island Construction Ltd and Plexus Limited (record 90655): no judgment day found in the text
- R v Godfrey, Carlington and others (record 90656): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Regina v Howitt, Lenworth (record 90657): no judgment day found in the text
- Re Application for guardianship of a minor child F (record 90658): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Rodriques, Victor v Mitchell, Byron (record 90660): no judgment day found in the text
- The Firearm Licensing Authority v The Minister of Labour and Social Security and The Industrial Disputes Tribunal (record 90667): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- The Administrator General for Jamaica (Administrator of the Estate of Ruunath Nadette Meredith also known as Ruunath Meredith) v The Administrator General for Jamaica (Administrator (record 90669): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Wedderburn, Tyler Horario (Personal representative of estate Amanie Dominic Wedderburn v Attorney General and Police Constable Vernon Ellis (record 90672): no judgment day found in the text
- Wint-Smith, Fay v Smith, Donald (record 90675): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Smart, Rainford v The Gleaner Company Limited and Eric Sibblings (record 90676): no judgment day found in the text
- Young, Michael and Young, Jacqueline et al v Kingston and St.Andrew Municipal Corporation and National Environmental and Planning Agency (record 90678): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Jamaica 1944 Constitution page 378-400 (record 90679): no judgment day found in the text
- Hall (Brenda Lee) v Hall (Leroy) and anor (record 90688): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Bailey (Llewelyn) v Colquhoun Bailey (Sharon) (record 90690): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- JC v Children's Advocate (The) (record 90692): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Lambie (Pameleta) v Lambie (Estate Leroy) (record 90696): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- M.W. v.P. and anor.pdf (record 90697): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Minister of Finance (The) et al v Bennett (Winsome) (record 90701): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Morrison (Mary Salome) v Morrison (Errol York St Aubyn) (record 90704): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Rowe (Sidney) v Levy (Michael) (record 90706): no judgment day found in the text
- Saddler (Angela) v Saddler (Samuel) and Hoilette (Fitzgerald) v Hoilette (Valda) et al (record 90707): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Stewart (Carol) v Stewart (Lauriston) (record 90710): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Satterswaite (Dawn) v Asset Recovery Agency and Allen (Terrence) v Asset Recovery Agency (record 90713): protected matter (title names a child, family or sexual-offence matter, or anonymised parties)
- Symbiote Investments Limited v The Spectrum Management Authority and Others (record 92708): no judgment day found in the text

## Licence

Judgments of Jamaican courts are public court records. Lexifina's arrangement, commit messages and tools: CC0 1.0. Source: Legal Information Portal of Jamaica (Ministry of Justice and Constitutional Affairs); its Terms of Use page is an unfilled template ("[Company Name]"), see jamaica-law's REPRODUCE.md.
