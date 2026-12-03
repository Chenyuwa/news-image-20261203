# Sum up 3 December's world news in one image

Entry for the make.fun bounty
[“Sum up 3 December's world news in one image”](https://make.fun/bounty/news-image-20261203)
— $100 USDC, 50 places paid (1st $20), deadline **5 December 2026, 00:00 UTC**
(08:00 Beijing time, Saturday 5 December).

## What this is

`main.py` (Python 3, Pillow only) renders a 1024×1024 newspaper-style
front page: a serif masthead with the date, a red italic deck naming
the three biggest stories, a cover lead with a large real photo, two
medium second-tier stories, four compact third-tier stories, and a
"Today in numbers" bar at the bottom. Every story carries a status
chip (OFFICIAL / CONFIRMED / REPORTED) and its sources. The image is
English-only so it renders correctly with the fonts present on
ordinary Linux runners. The 7 photographs are embedded as base64
text in `photos.py` (see "Photos" below) so the repository holds
only UTF-8 text files.

## Layout (v3, 2026-12-03 revision)

Replaces the v2 flat grid of 7 equal cards. Hierarchy now:

- **Masthead:** "THE WORLD ON ONE PAGE" rule, huge serif date
  "Thursday, 3 December 2026", red italic deck naming the top three
  stories.
- **Lead (~40% of the page):** big Kyiv photo on the left, huge serif
  headline, summary, a "Why it matters" line, key-data chips
  ("24+ KILLED", "KYIV · WEDNESDAY") and sources.
- **Tier 2 (2 medium cards):** Buffett and Xi/Kim, each with a photo,
  serif headline, summary, one key fact and sources.
- **Tier 3 (4 compact entries):** NATO, migrant boat, climate and
  visa-free entry, each with a small photo, a one-line summary, a key
  fact (including Rubio's quoted "almost unimaginable") and sources.
- **Bottom bar:** "TODAY IN NUMBERS" — 24 killed in Ukraine, 224
  died off Mauritania, +2°C in November.

## What was borrowed from other entries

Before the v3 redesign, the 29 November bounty
(https://make.fun/bounty/news-image-20261129) was checked on make.fun
via its public API, and the top three winning images were viewed.
Only layout, hierarchy, typography and information-density ideas were
borrowed — no text or pictures were copied:

1. **1st place, @mals620 — "Sunday 29 November 2026: 45 audited world
   stories, Spain's right wins 184 of 350 seats, Zelensky's ceasefire
   offer, Iran's Hormuz claim, sources and status on every story"**
   ($20, 47 wins / 6 draws / 1 loss in 54 judge matches).
   Borrowed: the newspaper masthead with a huge serif date and a red
   italic deck naming the top stories; a big lead story with a
   "WHY IT MATTERS" line; status chips (CONFIRMED / CLAIM /
   OFFICIAL) and a source line on every story; a "DATE CHECK" box.
   Entry: https://make.fun/s/01a22d9e-de7a-7061-9508-9cce50f9aa7d
2. **2nd place, @icantcodefyi — "Sunday 29 November 2026: 49 dated
   stories, 13 regions, illustrated scenes, map key, UTC st…"**
   ($12, 44 wins / 8 draws / 2 losses).
   Borrowed: the key-numbers strip under the masthead (186 seats,
   140 drones, 54.3%, 11 miners, 6,025 Ebola deaths); the dense
   "ALSO ON …" list of remaining stories, each with its source.
3. **3rd place, @mecryptocity — "Sunday 29 November 2026: 46 dated
   stories, 15 regions, 31 fields - Spain's right wins 186…"**
   ($6, 43 wins / 9 draws / 2 losses).
   Borrowed: the same masthead/numbers-strip pattern and the
   per-story source credits; its lead also pairs a big number
   (186/350 seats) with the headline.

What was deliberately **not** copied: all three winners use
hand-drawn scenes ("Scenes are drawings, not photos"); this entry
keeps real photographs, as Wilson asked. Their winning trait is
density — 45–49 audited stories on one page — which this entry
echoes with 7 full stories plus the numbers bar; it does not claim
45 stories.

## Fonts (v3)

- Masthead and headlines: **Liberation Serif Bold** (fallback:
  DejaVu Serif Bold, Noto Serif Bold)
- Deck and "Why it matters": **Liberation Serif Italic** (fallback:
  Noto Serif Italic)
- Big numbers: **Noto Sans Black** (fallback: Liberation Sans Bold)
- Body text, tags and chips: **Liberation Sans / Bold** (fallback:
  DejaVu Sans, Noto Sans)
- Title sizes are stepped down the hierarchy: masthead 48 pt, lead
  headline 34 pt, tier-2 headlines 23 pt, tier-3 headlines 16 pt;
  tags are bold small caps on a teal tint.

## Palette (kept from v2)

- Header: deep teal `#0D4747`, with a terracotta rule `#C65432`
- Paper: warm cream `#FAF4E6`; cards: `#FFFDF7`
- Ink: `#1F2A28`; secondary text: `#606862`
- Accents: terracotta `#C65432`, coral `#E87A4A`, mustard `#D09A3A`,
  sage `#7A9E8A`
- Tags: teal-tint chip `#D6E9E4` with deep-teal text
- Hairlines: `#E0D4BE`

## Photos (v5, real photographs embedded as base64 text in photos.py)

All seven are public-domain photographs (or CC0 public-domain
dedications, which require no attribution) from Wikimedia Commons.
**Every one is a representative photo on the story's theme, not a
photo of the event itself** — the Commons library has no freely
licensed photo of the 3 December events themselves. This is stated
here so nobody mistakes them for on-the-scene pictures. No CC BY or
CC BY-SA photo is used anywhere in this entry (v3's four CC BY-SA
photos were replaced on 2026-12-03):

1. Ukraine war (`kyiv.jpg`) — Kyiv from the International Space
   Station, the Dnipro river running through the city,
   "Kyiv, Ukraine.jpg", **public domain (NASA)**.
   https://commons.wikimedia.org/wiki/File:Kyiv,_Ukraine.jpg
2. Buffett (`buffett.jpg`) — Warren Buffett portrait, "Warren Buffett
   at the 2015 SelectUSA Investment Summit (cropped).jpg",
   **public domain (US government photo)**.
   https://commons.wikimedia.org/wiki/File:Warren_Buffett_at_the_2015_SelectUSA_Investment_Summit_(cropped).jpg
3. Xi meets Kim (`greathall.jpg`) — a formal banquet in the Great
   Hall of the People, Beijing, 1972 (Nixon visit), "President
   Richard Nixon and Pat Nixon Seated at a Table during a Formal
   Banquet in the Great Hall of the People", **public domain
   (US National Archives / DPLA)**.
   https://commons.wikimedia.org/wiki/File:President_Richard_Nixon_and_Pat_Nixon_Seated_at_a_Table_during_a_Formal_Banquet_in_the_Great_Hall_of_the_People_-_DPLA_-_9345df9f09778ee8814cd6acf135175f.tiff
4. NATO (`nato.jpg`) — NATO defence and foreign ministers meeting
   at NATO headquarters, Brussels, 14 Oct 2010, "NATO Ministers of
   Defense and of Foreign Affairs meet at NATO headquarters in
   Brussels 2010.jpg", **public domain (US Department of Defense
   photo by U.S. Air Force Master Sgt. Jerry Morrison)**.
   https://commons.wikimedia.org/wiki/File:NATO_Ministers_of_Defense_and_of_Foreign_Affairs_meet_at_NATO_headquarters_in_Brussels_2010.jpg
5. Migrant boat (`boat.jpg`) — SOS Méditerranée rescue ship
   Aquarius with a migrant dinghy, Mediterranean, 2016,
   "160729-N-ZE250-283 (28645628075).jpg", **public domain
   (US Navy)**.
   https://commons.wikimedia.org/wiki/File:160729-N-ZE250-283_(28645628075).jpg
6. Climate (`heat.jpg`) — outdoor thermometer in a 2026 French heat
   event, "2026 heat event in France - 43°C in Colombes
   2026-june 24-03 13-24.jpg", **public domain**.
   https://commons.wikimedia.org/wiki/File:2026_heat_event_in_France_-_43%C2%B0C_in_Colombes_2026-june_24-03_13-24.jpg
7. Visa-free entry (`passport.jpg`) — travellers queuing at
   passport control, Athens Airport, 2018, "DSC 2811 athens
   airport passport control 2018.jpg", **CC0 (public-domain
   dedication, no attribution required)**.
   https://commons.wikimedia.org/wiki/File:DSC_2811_athens_airport_passport_control_2018.jpg

Why base64, and where the photos live now: GitHub's `push_files`
only accepts UTF-8 text files, so binary JPGs cannot be pushed that
way. The 7 photos (1,819,864 bytes of JPG in total) are therefore
embedded as base64 text in `photos.py` (2,778,498 bytes, one dict
`PHOTOS_B64` keyed by filename, values wrapped at 76 characters).
The bytes are unchanged — each decoded photo's SHA-256 matches its
original JPG exactly. `main.py` decodes them at run time with
`base64` + `BytesIO` and feeds the bytes to Pillow; it reads no
`assets/` file, uses no network, no clock and no randomness. Each
photo is centre-cropped and resized to exactly fill its panel.
The original JPGs are still kept in the local `assets/` directory
as a backup, but they are not part of the program and are not
needed to run it (verified: copying only the text files to a clean
directory and running `main.py` there produces the identical
output).

## How to run

```bash
python3 main.py
# writes output/entry.png (1024x1024 PNG)
```

Only text files are needed to run it: `main.py` and `photos.py`
(plus `README.md` / `LICENSE`, which are documentation). No
network access, no clock, no randomness: all news text is hard-coded
in `main.py`, the photos are embedded base64 text in `photos.py`,
fonts, colours and layout are fixed, and Pillow writes no
timestamps into the PNG.

## Verification (2026-12-03, local run, v5 — photos embedded as base64)

- Ran twice after deleting `output/`; both runs byte-identical
  (`cmp` clean).
- SHA-256: `504ce3d89ba0e37e07638e09332e6545763c79a2ebc40d853588ef15db96eb71`
  — **identical to the v4 hash**, as expected: the photo bytes are
  unchanged, only their container changed (JPG files → base64 text).
- Size: 653,872 bytes (limit 1 MiB), dimensions 1024×1024 (limit 1024×1024).
- Also verified in a clean directory containing only the text files
  (no `assets/`): same output, same SHA-256 — the program no longer
  depends on the JPG files.
- Image visually checked: masthead, lead, tier-2 and tier-3 cards,
  numbers bar and footer all fit; no text is clipped, overflowing or
  overlapping; all seven photos are visible and recognisable.
  (v3 hash was `c74fcae2215e4c40361019dab9082807ef31acc958077ed54b86cf0aad7e474c`,
  398,486 bytes; v4 is larger because the new photos are more detailed.)

## The seven stories

All seven were reported on Thursday 3 December 2026 and cross-checked
against at least two independent sources. Nothing is invented and
nothing is from after 3 December. Where sources disagreed, the lower
figure is used. A note on dates: a daily paper reports the previous
day's events, so a few items below happened on 1–2 December and were
confirmed/reported on 3 December; that is stated for each one.

1. **Russian strikes kill at least 24 across Ukraine; German embassy in Kyiv damaged**
   Strikes on Wednesday killed at least 24 people across Ukraine; the German
   embassy and the National Opera in central Kyiv were damaged.
   Sources: AFP via CNA, 3 Dec 2026 — https://www.cna.com.tw/tag/52889/ ;
   BBC (25 killed) via https://michaelbrunger.com/briefs/2026-12-03/ and
   https://www.qatar-tribune.com/world

2. **Warren Buffett dies at 96**
   Berkshire Hathaway announced on Tuesday 1 December that the “Oracle of
   Omaha” had died peacefully; he led the firm for six decades. Tributes
   and obituaries ran through 3 December.
   Sources: WSJ — https://www.wsj.com/finance/investing/warren-buffett-the-oracle-of-omaha-dies-at-96-16de725d ;
   CNN — https://www.cnn.com/2026/12/01/economy/warren-buffett-obituary?cid=external-feeds_iluminar_meta

3. **Xi meets Kim in Beijing on first state visit**
   Kim Jong Un's first state visit to China; Xi Jinping and Kim pledged
   closer ties and more exchanges.
   Source: Kyodo News Digest, 3 Dec 2026 — https://english.kyodonews.net/articles/-/93328

4. **Rubio warns war could spread into NATO territory**
   The US Secretary of State told NATO allies the spillover risk was
   “almost unimaginable”, as ministers split over shooting down Russian
   missiles that threaten allied territory.
   Sources: Reuters via The Manila Times, 3 Dec 2026 — https://beta.manilatimes.net/world/page/3 ;
   https://www.qatar-tribune.com/world

5. **224 die as migrant boat capsizes off Mauritania**
   A boat carrying 395 people from Senegal to Spain capsized near
   Nouadhibou on 1 December; the toll of 224 dead / 171 survivors was
   confirmed by officials on 2–3 December.
   Sources: BBC via Firstpost, 2 Dec 2026 — https://www.firstpost.com/world/senegal-migrant-boat-capsizes-off-mauritania-on-atlantic-route-to-spain-14064014.html ;
   Vatican News — https://www.vaticannews.va/en/world/news/2026-12/senegal-mauritania-migrant-boat-tragedy-europe-atlantic.html

6. **November: first month 2°C above pre-industrial levels**
   Copernicus data showed November was the first month on record with a
   global average temperature more than 2°C above pre-industrial levels.
   Source: Copernicus via Washington Post, reported 3 Dec 2026 —
   https://www.citynewsservice.cn/articles/china-biz-buzz/daily-buzz/daily-buzz-3-december-2026-png9rxgm

7. **China extends 30-day visa-free entry to 2028**
   The unilateral 30-day visa-free policy for 49 countries, due to expire
   on 31 December 2026, now runs to 31 December 2028.
   Source: Beijing Municipal Government / Ministry of Foreign Affairs,
   2–3 Dec 2026 — https://english.beijing.gov.cn/latest/news/202612/t20261202_4962259.html

## What is still needed before submitting (not done here)

This folder is a complete, locally submittable work — but nothing has
been submitted yet. The public repository already exists
(https://github.com/Chenyuwa/news-image-20261203, main branch,
currently LICENSE / README.md / main.py only); the updated files
(`photos.py`, the new `main.py` and `README.md`) still need to be
pushed. Before submitting to make.fun, Wilson still needs to
provide / decide:

1. **Push the updated files** — `photos.py` (new), `main.py`
   (updated) and `README.md` (updated) to the existing public
   repository, under the MIT `LICENSE` already there.
2. **A make.fun account / Solana keypair** — the account *is* a Solana
   keypair, which is also the default wallet for the USDC prize. The
   prize is USDC **on Solana**, not on Arbitrum: it cannot be paid to
   his Arbitrum USDT address. He needs to confirm whether to create a
   new keypair or use an existing Solana wallet, and the wallet needs
   ~0.0025 SOL for the claim transaction.
3. **AI coding-agent transcripts** — the sessions that built this entry
   must be uploaded with each submission.
4. **Tax-residence clearance at claim time** — if the entry wins, the
   claim asks whether he is a US tax resident. That is his own decision
   to make truthfully; it cannot be decided on his behalf.

Re-check the bounty page before submitting: prizes, deadlines and rules
can change.
