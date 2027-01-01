# Social SEO Toolkit

Caption quality checks for Instagram, TikTok, Facebook, LinkedIn and YouTube, built by Prime Prospect B2B.

## What it does

- Enforces hashtag caps per platform: Instagram, TikTok and Facebook 5, LinkedIn 3, YouTube 3.
- Checks the call to action: DM BRAND on Instagram, Facebook and TikTok, comment BRAND on YouTube, Lets connect on LinkedIn.
- Bans em dashes and bait phrases in captions.
- Checks the keyword appears in the first line.
- Generates rotated, duplicate free hashtag sets from a keyword bank.
- Extracts ranked keyword phrases from scripts and captions.
- Converts audience posting slots to Pakistan time with daylight saving handled, shown with AM or PM.
- Scores comment sentiment for weekly review.

## Install

```bash
pip install -r requirements.txt
python social_seo.py --help
```

The caption, hashtag and timing commands use only the Python standard library. The keyword and sentiment commands use the packages in `requirements.txt`.

## Commands

```bash
python social_seo.py qc --platform instagram --keyword "SaaS explainer video" "caption text"
python social_seo.py hashtags --pillar dashboard --platform instagram --seed 2
python social_seo.py keywords "script text"
python social_seo.py timing --date 2026-12-29 --time 12:00 --zone America/New_York
python social_seo.py sentiment "comment text"
```

## Demo

```bash
$ python social_seo.py hashtags --pillar dashboard --platform instagram --seed 2
#UXDesign #UIDesign #ProductDesign #UIUXDesign #ProductMarketing

$ python social_seo.py timing --date 2026-12-29 --time 12:00 --zone America/New_York
Audience: Tuesday 2026-12-29 12:00 PM EST
Pakistan: Tuesday 2026-12-29 10:00 PM PKT
```

## Tests

```bash
python -m unittest discover -s tests -t .
```

The tests cover the per platform call to action, hashtag caps, duplicate hashtags, daylight saving conversion and readability counts. They need no extra packages.

## Dependencies and licences

- rake-nltk, MIT
- vaderSentiment, MIT
- nltk, Apache 2.0

No GPL or AGPL dependency is used.

## Licence

MIT. See LICENSE.

Built by Muhammad Naveed, Founder of Prime Prospect B2B. Lets connect on LinkedIn: https://www.linkedin.com/company/primeprospectb2b/
