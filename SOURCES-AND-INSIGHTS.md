# Lending Rate Beacon — Sources, Correlation, Insights, Audience

- Rule: every number primary source only
- Rule: every post shows as-of date per number
- Rule: delayed public data, never call live
- Rule: signal, not prediction, not lock advice

## 1. Sources used — exact detail

### MORTGAGE30US — 30Y fixed mortgage average

- Publisher: Freddie Mac PMMS, via FRED
- Series page: https://fred.stlouisfed.org/series/MORTGAGE30US
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=MORTGAGE30US&cosd=2023-01-01
- Unit: percent, weekly average, points/fees not included in rate alone
- Frequency: weekly, Freddie Mac publishes Thursday
- Check: Thursday after release, plus weekday pull to catch FRED posting
- Why: borrower-facing price of money, headline number
- Critical: weekly average lags daily market moves
- Critical: survey rate, not a lock quote for any borrower
- Critical: never compare to today's 10Y without labelling date mismatch

### MORTGAGE15US — 15Y fixed mortgage average

- Publisher: Freddie Mac PMMS, via FRED
- Series page: https://fred.stlouisfed.org/series/MORTGAGE15US
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=MORTGAGE15US&cosd=2023-01-01
- Unit: percent, weekly average
- Frequency: weekly, Thursday
- Check: Thursday
- Why: refinance/refi-incentive and equity-rich borrower signal
- Critical: 15Y-30Y gap narrowing = term premium / lender pricing pressure
- Critical: same survey lag as 30Y

### DGS10 — 10Y Treasury yield

- Publisher: U.S. Treasury / H.15, via FRED
- Series page: https://fred.stlouisfed.org/series/DGS10
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2023-01-01
- Unit: percent, daily, business days only
- Frequency: daily
- Check: every weekday morning pull
- Why: anchor for mortgage pricing, spread denominator
- Critical: FRED posting lags market close, holiday gaps normal
- Critical: yield up = bond price down, never invert in copy

### DGS2 — 2Y Treasury yield

- Publisher: U.S. Treasury / H.15, via FRED
- Series page: https://fred.stlouisfed.org/series/DGS2
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS2&cosd=2023-01-01
- Unit: percent, daily
- Frequency: daily
- Check: every weekday
- Why: Fed policy expectation proxy, front end of curve
- Critical: 2Y moves fastest on CPI/jobs/Fed speakers
- Critical: 10Y-2Y slope = curve shape, not recession proof alone

### DFII10 — 10Y real yield (TIPS)

- Publisher: U.S. Treasury / H.15, via FRED
- Series page: https://fred.stlouisfed.org/series/DFII10
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFII10&cosd=2023-01-01
- Unit: percent, daily, inflation-adjusted yield
- Frequency: daily
- Check: every weekday
- Why: real cost of money after expected inflation
- Critical: real yield rising = financial conditions tightening even if CPI flat
- Critical: identity check: DGS10 approx DFII10 + T10YIE

### T10YIE — 10Y breakeven inflation

- Publisher: FRED calculation from Treasury/TIPS
- Series page: https://fred.stlouisfed.org/series/T10YIE
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10YIE&cosd=2023-01-01
- Unit: percent, daily, market-implied average inflation next 10Y
- Frequency: daily
- Check: every weekday
- Why: expected inflation, separate from current inflation
- Critical: 2.1-2.2% = contained near Fed 2% target, NOT hot
- Critical: never call breakeven current inflation
- Critical: breakeven can move on liquidity/TIPS technical, not only expectations

### CPIAUCSL — CPI index, seasonally adjusted

- Publisher: Bureau of Labor Statistics, via FRED
- Series page: https://fred.stlouisfed.org/series/CPIAUCSL
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL&cosd=2023-01-01
- Unit: index level, beacon calculates YoY percent
- Frequency: monthly, usually mid-month for prior month
- Check: release morning, then monthly
- Why: headline current inflation, market-moving print
- Critical: index level is not percent, YoY must be calculated
- Critical: YoY can stay high while month-on-month falls, report both directions
- Critical: no consensus source in v1, never claim surprise

### CPILFESL — Core CPI index, seasonally adjusted

- Publisher: Bureau of Labor Statistics, via FRED
- Series page: https://fred.stlouisfed.org/series/CPILFESL
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPILFESL&cosd=2023-01-01
- Unit: index level, beacon calculates YoY percent
- Frequency: monthly, same release as CPI
- Check: CPI release morning
- Why: underlying inflation excluding food/energy, shelter-heavy
- Critical: shelter lag makes core CPI slow to turn
- Critical: core CPI usually runs above core PCE, do not mix targets

### PCEPILFE — Core PCE price index

- Publisher: Bureau of Economic Analysis, via FRED
- Series page: https://fred.stlouisfed.org/series/PCEPILFE
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=PCEPILFE&cosd=2023-01-01
- Unit: index level, beacon calculates YoY percent
- Frequency: monthly, usually end of month
- Check: PCE release morning
- Why: Fed preferred inflation gauge, 2% target refers to PCE
- Critical: revisions happen, prior month can change
- Critical: core PCE above 3% = Fed easing constrained, even if CPI cools

### SOFR — Secured Overnight Financing Rate

- Publisher: Federal Reserve Bank of New York, via FRED
- Series page: https://fred.stlouisfed.org/series/SOFR
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=SOFR&cosd=2023-01-01
- Unit: percent, overnight, daily business days
- Frequency: daily, published next business morning
- Check: weekday pull
- Why: funding/liquidity stress, ARM/floating-rate linkage
- Critical: SOFR spike vs Fed target = funding stress flag
- Critical: quarter-end SOFR wiggles are technical, not always stress

### DPRIME — Bank prime loan rate

- Publisher: Federal Reserve H.15, via FRED
- Series page: https://fred.stlouisfed.org/series/DPRIME
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DPRIME&cosd=2023-01-01
- Unit: percent, daily series, changes only when Fed moves
- Frequency: changes after FOMC moves, otherwise flat
- Check: after FOMC
- Why: HELOC, credit card, small-business loan pricing anchor
- Critical: prime approx Fed upper bound + 3%, check identity
- Critical: flat prime with moving SOFR = bank vs market funding gap

### DFEDTARU — Fed funds target upper bound

- Publisher: Federal Reserve, via FRED
- Series page: https://fred.stlouisfed.org/series/DFEDTARU
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU&cosd=2023-01-01
- Unit: percent, daily series, step changes at FOMC
- Frequency: 8 FOMC meetings/year, emergency moves rare
- Check: FOMC days
- Why: policy stance anchor for 2Y, prime, SOFR
- Critical: target range upper bound, not effective fed funds rate
- Critical: market prices path via 2Y before Fed acts, gap = expectation

### UNRATE — Unemployment rate

- Publisher: Bureau of Labor Statistics, via FRED
- Series page: https://fred.stlouisfed.org/series/UNRATE
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE&cosd=2023-01-01
- Unit: percent, monthly, seasonally adjusted
- Frequency: monthly, usually first Friday
- Check: jobs release morning
- Why: labour slack, Fed dual mandate, credit quality backdrop
- Critical: rate can rise from participation, not only job losses
- Critical: revisions + household survey noise, one print is not trend

### ICSA — Initial jobless claims

- Publisher: U.S. Department of Labor, via FRED
- Series page: https://fred.stlouisfed.org/series/ICSA
- Raw CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=ICSA&cosd=2023-01-01
- Unit: persons, weekly, seasonally adjusted
- Frequency: weekly, Thursday
- Check: Thursday
- Why: fastest labour deterioration signal
- Critical: holiday/weather weeks distort, use 4-week direction
- Critical: claims level vs change: low level + rising trend still matters

## 2. Check schedule summary

- Weekday 6:45 AM ET automated pull: DGS10, DGS2, DFII10, T10YIE, SOFR, DPRIME, DFEDTARU
- Thursday: MORTGAGE30US, MORTGAGE15US, ICSA
- Monthly release mornings: CPIAUCSL, CPILFESL, PCEPILFE, UNRATE
- FOMC days: DFEDTARU, then DGS2 reaction next pull
- Event alert thresholds v1: 10Y or 2Y move 10+ bps vs prior pull, spread move 15+ bps, claims jump, CPI/PCE release day
- Missing/stale headline series: publish nothing, label STALE/MISSING

## 3. How sources correlate — pressure chain

- CPI/core PCE sticky up -> Fed easing delayed -> DFEDTARU stays high -> DGS2 stays high
- DGS2 up + DFII10 up -> financial conditions tighten -> DGS10 up
- DGS10 up -> MORTGAGE30US up, unless spread compresses
- Spread = MORTGAGE30US - DGS10: lender/MBS risk, volatility, capacity, guarantee/servicing costs
- T10YIE contained + CPI sticky = current pain, anchored expectations
- T10YIE rising + DFII10 flat = inflation fear driving yields
- DFII10 rising + T10YIE flat = real tightening driving yields
- UNRATE/ICSA weakening -> easing expectation -> DGS2 falls first, DGS10 follows less
- SOFR stress -> funding cost up -> lender margin/warehouse pressure -> spread wider
- DPRIME follows DFEDTARU: HELOC/card borrowers feel Fed with lag, mortgage borrowers feel DGS10+spread daily

## 4. Ten-plus insight examples (combination -> inference -> ops action)

1. CPI YoY up, core PCE up, T10YIE flat 2.1% -> current inflation sticky, expectations anchored -> no relief narrative, lock discipline, fallout watch
2. CPI down, DGS2 down 15 bps, DGS10 down 5 bps -> market pricing easing, long end unconvinced -> refi enquiries up, do not promise rate drops
3. DGS10 down, spread up 20 bps, MORTGAGE30US flat -> Treasury relief eaten by spread -> borrower explanation script, lender margin check
4. DGS10 up, spread down, MORTGAGE30US flat -> spread absorbing shock -> pipeline stable, monitor volatility not headline yield
5. DFII10 up, T10YIE down, DGS10 up -> real tightening, disinflation fear mix -> credit tightening, DTI/LTV overlays watch
6. T10YIE up through 2.5%, CPI up -> expectations unanchoring risk -> Fed hawkish risk, extension/hedge cost up
7. ICSA rising 4 weeks, UNRATE up, DGS2 down -> labour cracking, easing priced -> purchase demand soft, credit quality watch, capacity plan down
8. UNRATE flat, CPI sticky, DFEDTARU high, DPRIME high -> higher-for-longer -> HELOC/card stress, debt-consolidation enquiry up
9. SOFR spike above target range, spread wider -> funding stress -> warehouse line cost, lock extension pricing, counterparty watch
10. MORTGAGE15US gap to 30Y narrows sharply -> term pricing distortion -> 15Y refi pitch weakens, check lender rate sheets
11. DGS10-DGS2 curve steepens from inversion with UNRATE rising -> late-cycle easing pattern -> volume mix shift refi vs purchase planning
12. Core PCE down 3 months, T10YIE contained, spread compressing -> genuine relief chain complete -> refi capacity, marketing spend, hiring trigger

## 5. Audience per insight

- Lending ops heads: spread, fallout, capacity, lock discipline (examples 1,3,4,12)
- Capital markets / secondary: DGS10, spread, DFII10, T10YIE, curve (2,3,5,6,11)
- Loan officers: borrower explanation, refi trigger, 15Y vs 30Y (3,10,12)
- Bank/credit-union ALCO/treasury: SOFR, prime, DFEDTARU, curve (8,9,11)
- Risk/compliance: credit quality, overlays, funding stress (5,7,9)
- Fintech/IT leaders: MCP signal inside workflow, all examples as machine-readable brief
- Servicing: delinquency backdrop UNRATE/ICSA, HELOC prime resets (7,8)

## 6. Critical watch list

- Date mismatch: weekly mortgage vs daily Treasury, always label
- Index vs percent: CPI/PCE YoY calculated, show index in raw table
- Breakeven contained is not hot, current sticky is the pain
- No consensus source: never claim surprise in v1
- Holiday gaps: missing daily value is normal, not zero
- Revisions: PCE/jobs prior values can change, note vintage
- Spread arithmetic shown every time: 30Y minus 10Y, in bps
- One print is not trend: claims/CPI need direction over releases

## 7. U.S. Lending Market Intelligence Framework — integrated expansion

- Purpose: public-data intelligence on secondary-market demand, credit conditions, lender pricing
- Hypothesis: securitization activity, collateral quality, due-diligence findings lead future rates/spreads/credit availability
- Beacon v1 = macro/rates layer only (14 FRED series above), signal not prediction
- Framework below = expansion roadmap, forecast outputs internal/model-labelled only until back-tested
- Rule: observed fact vs estimate vs inferred relationship always separated
- Rule: missing = "not disclosed", never zero

### 7.1 Market coverage (category = own benchmark + spread model + index)

- 30Y fixed: 10Y Treasury, agency MBS/TBA, specified-pool pay-ups, whole-loan bids
- 15Y: Treasury curve, agency MBS, TBA execution, prepayment expectations
- Jumbo/portfolio: Treasury curve, bank funding cost, whole-loan bids, private-label RMBS
- FHA/VA/USDA: Treasury curve, Ginnie Mae MBS execution, servicing/securitization activity
- Non-QM/DSCR: Treasury, SOFR, non-agency RMBS issuance, loan-level collateral, investor demand
- HELOC/second lien: Prime, SOFR, Treasury, second-lien ABS spreads/losses/delinquency
- Reverse: Treasury curve, HMBS issuance, collateral/prepayment performance
- Auto: Treasury, ABS spreads/issuance, delinquencies, losses
- Credit cards: Prime, SOFR, ABS issuance, excess spread, charge-offs
- Personal/student: SOFR, Treasury, consumer ABS, underwriting mix, delinquency/losses
- Small business: Prime, SOFR, securitization, loan performance
- C&I: SOFR, Prime, syndicated spreads, CLO activity, defaults/recoveries
- CRE/multifamily/construction: Treasury, swaps, SOFR, CMBS, agency multifamily, loan sales, delinquency
- Equipment: Treasury, swaps, equipment ABS, collateral performance
- Agriculture: Prime, Treasury, Farm Credit benchmarks, ag credit performance/funding
- Bridge/private credit: SOFR, private funding cost, spreads, loan sales, securitization, defaults
- Single all-market index = dashboard only, never replaces category models

### 7.2 Six data layers

- A Macro/rates: CPI/core, PCE/core, employment/wages/openings, GDP/spending, fed funds + expectations, SOFR/Prime, 2Y/5Y/10Y/30Y, curve slope/volatility, inflation expectations, deposit costs — beacon v1 covers subset
- B Secondary markets: agency MBS/TBA, whole-loan bids where public, jumbo/non-agency RMBS, CRT, auto/card/personal ABS, CMBS, CLO, issuance volume/size/coupon/spread/collateral mix, prepay/delinquency/default/loss/recovery
- C Credit/due diligence: exception rates, material/non-material defects, income/employment docs, appraisal, title/lien, ATR/QM, tape discrepancies, repurchase/indemnification, delinquency/default/severity/recovery, rating surveillance/downgrades
- D Lender economics/funding: deposit cost/mix, loan yields, NIM, liquidity/capital, balance-sheet capacity, warehouse funding, regulatory capital, production/gain-on-sale disclosure
- E Demand/availability: applications/originations, purchase/refi mix, approval/denial, LTV/DTI, credit score mix, Fed SLOOS, consumer credit growth/delinquency, commercial standards/demand
- F Transaction intelligence: SEC EDGAR structured securitization records (7.3)

### 7.3 SEC EDGAR transaction intelligence

- Capture per deal: name/type, filing date/form/accession/URL, issuing trust, sponsor, depositor, seller(s), originator(s), underwriter/initial purchaser, due-diligence provider(s), rating agency, servicer/master servicer, trustee, asset type, loan count/UPB, product/collateral traits, diligence findings/exception grades/scope, valuation/tape results, rating grades/surveillance, named purchaser only if disclosed, exhibit + page/section refs
- Roles kept separate: seller ≠ originator ≠ sponsor ≠ depositor ≠ underwriter/initial purchaser ≠ named purchaser ≠ security holder; never infer one from another
- Filing types: ABS-15G (third-party diligence findings, reps/warranties, repurchase), prospectus supplements (structure/parties/collateral/sellers/servicing/risk), registration statements + exhibits, 8-K + transaction agreements (purchase/pooling/servicing), ABS-EE (asset-level), 10-D (distribution/performance), rating reports/surveillance
- Rule 15Ga-2: diligence findings on ABS-15G before first sale of certain rated ABS; applicability varies, read actual filing/exhibits
- Limitation: ultimate beneficial investors not consistently disclosed; initial purchaser ≠ final holder; bilateral whole-loan trades without public filing absent from EDGAR
- Provider history: deal count, UPB/loan count, asset classes/products, sponsors/sellers/originators served, rating agencies, review types, exception/defect trends, relationship changes, repeat/concentration
- Relationship graph: seller/originator → sponsor/depositor → trust, plus diligence/rating/underwriter/servicer/trustee/named purchaser; evidence filing/exhibit/page/exact role wording; confidence = explicitly disclosed / supported by document / inferred-requires validation / not disclosed
- Trend analytics: deal count/issuance by month/quarter, size/loan count, product mix (prime/jumbo/non-QM/DSCR/second lien), seller/originator concentration, sponsor/depositor activity, diligence provider share/repeat, rating participation, collateral by vintage, exception/defect trends, documentation/underwriting change, securitization vs mortgage rates/MBS spreads

### 7.4 Secondary Lending Market Pressure Index (SLMPI) — provisional

- Secondary spreads/valuations 25%, issuance/investor demand 15%, credit performance 20%, diligence/collateral quality 15%, lender funding/liquidity 15%, standards/demand 10%
- Direction consistent: wider spreads, weaker issuance, worse collateral, tighter standards = more pressure
- Weights are hypotheses: calibrate on history, out-of-sample test, never present as proven
- Separate index per category: agency, jumbo/portfolio, non-QM/DSCR, auto, cards/personal, CRE, C&I

### 7.5 Forecasting framework (internal until validated)

- Horizons: 1-3m rate sheets/locks/execution/margin; 3-6m product pricing/pipeline/funding/capacity; 6-12m allocation/product mix/underwriting/market entry
- Econometric: rates/spreads vs Treasury/curve, SOFR/funding, MBS/ABS spreads, issuance/pricing, credit performance, diligence findings, funding/liquidity, standards/demand; lagged variables test lead effects
- Leading-indicator: EDGAR deal count/size, seller/sponsor activity, diligence provider activity, exception trends, rating grades, RMBS/ABS issuance, secondary spreads vs later pricing/availability/standards
- Scenario: base / easing (funding+spreads improve, demand up, credit expands) / stress (funding/spreads up, collateral weakens, issuance slows, credit tightens); direction + range, assumptions labelled
- Public beacon rule unchanged: no prediction in posts until back-test proves skill; model ranges labelled estimate with confidence

### 7.6 Strategy outputs

- Forward rate/product ranges, primary-secondary spread change, gain-on-sale/execution, product spread outlook, refi/purchase outlook, underwriting/documentation alerts, loan-sale/securitization execution signals, funding/liquidity pressure, product/channel mix, participant activity, investor-appetite/credit early warnings
- Every forecast shows: current observed level, forecast range, direction, drivers, confidence, timestamp, assumptions/limitations

### 7.7 Additional public sources

- FRED https://fred.stlouisfed.org/ — rates/macro/financial series
- BLS https://www.bls.gov/data/ — inflation/employment/wages
- BEA https://www.bea.gov/data — GDP/income/spending
- NY Fed SOFR https://www.newyorkfed.org/markets/reference-rates/sofr
- Treasury yields https://home.treasury.gov/resource-center/data-chart-center/interest-rates
- SEC EDGAR https://www.sec.gov/edgar/search/ — ABS-15G/prospectus/8-K/ABS-EE/10-D/exhibits
- Form ABS-15G https://www.sec.gov/about/forms/formabs-15g.pdf
- FDIC https://www.fdic.gov/quarterly-banking-profile — bank balance sheets
- Fed SLOOS https://www.federalreserve.gov/data/sloos.htm — standards/demand
- FFIEC https://www.ffiec.gov/ — call-report data
- Fannie Mae https://capitalmarkets.fanniemae.com/ — mortgage/housing data
- Freddie Mac https://www.freddiemac.com/research — mortgage data/research
- Ginnie Mae https://www.ginniemae.gov/ — MBS disclosure/program
- SIFMA https://www.sifma.org/resources/research/ — MBS/securities statistics
- CFPB HMDA https://www.consumerfinance.gov/data-research/hmda/ — application/origination
- NY Fed Household Debt https://www.newyorkfed.org/microeconomics/hhdc — household credit/delinquency
- Fed G.19 https://www.federalreserve.gov/releases/g19/ — consumer credit
- Rating agencies: Fitch, Moody's, KBRA, S&P Global Ratings — reports/surveillance
- Access limits recorded; unavailable detail ≠ zero activity

### 7.8 Data quality/governance

- Preserve source/filing URLs; filing date vs period vs retrieval date separate
- Normalize entity names + alias table; roles distinct; exhibit/page refs retained
- Missing = not disclosed; facts vs calculated vs inferred separated; revisions tracked
- Deduplicate filings/exhibits; validate extraction vs source; historical vintages kept, no look-ahead bias
- EDGAR pipeline: identify filings → metadata/indexes → parse filing/exhibits → parties/roles → diligence/rating exhibits → collateral/performance → entity linking → manual sample validation → publish record + confidence flags

### 7.9 Implementation sequence

- Phase 1 core mortgage/macro dashboard: beacon v1 done, add agency MBS/housing, history, update schedule, pricing/spread dashboard
- Phase 2 EDGAR: mortgage ABS-15G + prospectus/transaction docs, party extraction, collateral/diligence capture, relationship graph, provider history
- Phase 3 expansion: non-agency RMBS, CRT, auto/consumer ABS, CMBS, CLO, performance/delinquency/loss/issuance, category SLMPI
- Phase 4 forecasting/validation: lead/lag estimation, back-test 1-3/3-6/6-12m, forecast vs actual, calibrate weights/confidence
- Phase 5 strategy: product pricing outlook, scenarios/alerts, participant tracking, pricing/underwriting/funding/product decisions

### 7.10 Design principle

- Market prices: what investors/funding price today
- Transaction behaviour: who sells/securitizes/reviews/rates/underwrites/purchases, where disclosed
- Collateral quality: diligence, rating, performance evidence on underlying credit
- EDGAR strongest on behaviour + quality; combine with pricing/performance for forward view
- Critical limitation restated: EDGAR ≠ complete whole-loan trade or beneficial-holder database; buyer identity only when filing expressly discloses it
## 8. Publishing requirements per source (checked 2026-12-30)

- Correction to earlier shorthand: not blanket "all legal" — FRED rights are series-specific, label controls
- FRED terms: https://fred.stlouisfed.org/legal/terms_of_use.html
- Three labels: Public Domain: Citation requested / Copyrighted: Citation required / Copyrighted: Pre-approval required
- Newsletter/commercial display allowed for first two labels with attribution to FRED + original source
- Pre-approval series: written permission from owner before non-personal use, FRED cannot grant it — beacon bans these series
- No endorsement implication, no FRED/Fed logo/trademark use, keep copyright notices intact
- No excessive/disruptive scraping, no replicating FRED experience, no wholesale download
- No storing/caching/archiving FRED content or incorporating into database/compilation for third parties — publish derived brief + attribution, do not redistribute raw dataset/archive
- Production access: register FRED API key, use API not graph CSV scraping, display notice: "This product uses the FRED® API but is not endorsed or certified by the Federal Reserve Bank of St. Louis."
- App for other users: link FRED Terms, state users bound by them, privacy policy if user data collected
- Graphs downloaded from FRED: keep FRED logo + credit notice, do not alter

### 8.1 Beacon 14 series — label verified on series page 2026-12-30
- Copyrighted: Citation required: MORTGAGE30US, MORTGAGE15US (Freddie Mac), T10YIE (St. Louis Fed), SOFR (NY Fed)
- Public Domain: Citation requested: DGS10, DGS2, DFII10, CPIAUCSL, CPILFESL, PCEPILFE, DPRIME, DFEDTARU, UNRATE, ICSA
- Pre-approval required: none in v1 — keep it that way, check label before adding any series

### 8.2 Original-source requirements
- Freddie Mac PMMS: citation "Freddie Mac, Primary Mortgage Market Survey®, retrieved from FRED, Federal Reserve Bank of St. Louis." + as-is/no-warranty disclaimer + Copyright Freddie Mac notice; no logo, no endorsement; do not scrape freddiemac.com programmatically without written consent — use FRED route
- BLS (CPI/core CPI/unemployment): public domain, cite BLS as source, BLS cannot vouch for derived analysis, no BLS emblem
- BEA (core PCE): public domain, cite BEA, not endorsed/certified by BEA if using BEA API
- Federal Reserve Board H.15 (Treasury yields, prime, target): public domain, cite Board of Governors, no Fed seal/endorsement
- NY Fed (SOFR): copyrighted citation required via FRED, cite NY Fed via FRED, NY Fed terms apply
- St. Louis Fed (T10YIE): copyrighted citation required, cite St. Louis Fed via FRED
- DOL (initial claims): public domain, cite U.S. Department of Labor via FRED

### 8.3 Attribution footer for every post/page (factored into design)
- "Sources: Freddie Mac PMMS, BLS, BEA, Federal Reserve, NY Fed, U.S. Treasury/DOL via FRED, Federal Reserve Bank of St. Louis. As-of dates shown. Delayed public data, not live, not prediction, not lock advice. Not endorsed by FRED, Freddie Mac, or any agency. Freddie Mac data as-is, no warranties."
- Blog/newsletter: full source table with series IDs + URLs under footer
- Telegram/X short post: short footer + link to full source table
- MCP app: FRED API notice prominent + Terms link + user-bound statement

### 8.4 Design changes required before commercial launch
- Switch pull from graph CSV to FRED API with registered key (secret in GitHub Actions)
- Stop archiving raw FRED history in repo/database; keep only published brief + attribution + retrieval timestamp
- Add label check step before any new series: pre-approval = reject or get owner written permission
- Phase 2+ sources (EDGAR, rating agencies, SIFMA, GSEs): check each terms before use, rating/SIFMA content often restricted, EDGAR filings public but exhibits may carry third-party copyright
- This section is operational summary, not legal advice; commercial paid tier = get counsel review

## 9. Prohibited-use compliance map
- Endorsement suggestion: PASS — footer states not endorsed, no Fed/FRED logo/seal
- Take all FRED data / replicate essential FRED experience: PASS — 14-series subset, own analysis/ops layer, no series search, no bulk download, no database product
- Alter FRED visualizations: PASS — own ECharts graph, nothing copied/altered from FRED site; if FRED embed ever used, logo/titles/axes untouched
- Disruptive mining/scraping: CONDITIONAL — daily 14-series pull is low volume, not disruptive; switch graph-CSV script to registered FRED API key before commercial launch to remove script/scraper ambiguity
- Redistribute third-party proprietary content commercially: CONDITIONAL — citation-required series (Freddie Mac PMMS, SOFR, T10YIE) may be displayed in newsletter/blog with attribution; raw dataset redistribution, bulk export, paid data feed/API reselling their values = written permission required first
- Paid tier boundary: charge for analysis/workflow/alerts/judgment, never for raw FRED/Freddie dataset access

- Boundary (2026-12-30): beacon/trend graph is Vijay personal blog, not Refactos — no Refactos domain, branding, colours, or company attribution; personal GitHub/Pages or personal blog embed only

- Compliance boundary (2026-12-30): Vijay is personally a licensed NMLS loan officer. No rate prediction, no lock advice, no offer of credit, no personalised advice in beacon. Ops-impact interpretation is personal opinion only, labelled as such, explained in educational webinar/expert sessions, not spoon-fed daily obligation. Historic chart: open public page with attribution (lead magnet/SEO), gated layer is daily brief + Telegram/Slack + email list; access code only if chart later becomes member product, account login preferred over shared code.
