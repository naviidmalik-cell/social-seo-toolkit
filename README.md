# Social SEO Toolkit

Caption quality checks for Instagram, TikTok, Facebook, LinkedIn and YouTube, built by Prime Prospect B2B.

## What it does

- Enforces hashtag caps per platform: Instagram, TikTok and Facebook 5, LinkedIn 3, YouTube 3.
- Checks the call to action: DM BRAND on Instagram, Facebook and TikTok, comment BRAND on YouTube, Lets connect on LinkedIn.
- Bans em dashes and bait phrases in captions.
- Checks the keyword appears in the first line.
- Generates rotated hashtag sets from a keyword bank.
- Extracts ranked keyword phrases from scripts and captions.
- Converts audience posting slots to Pakistan time with daylight saving handled.
- Scores comment sentiment for weekly review.

## Install

```bash
pip install -r requirements.txt
python social_seo.py --help
```

## Commands

```bash
python social_seo.py qc --platform instagram --keyword "SaaS explainer video" "caption text"
python social_seo.py hashtags --pillar dashboard --platform instagram --seed 2
python social_seo.py keywords "script text"
python social_seo.py timing --date 2026-12-29 --time 12:00 --zone America/New_York
python social_seo.py sentiment "comment text"
```

## Dependencies and licences

- rake-nltk, MIT
- vaderSentiment, MIT
- google-api-python-client, Apache 2.0
- nltk, Apache 2.0

## Licence

MIT. See LICENSE.

Built by Muhammad Naveed, Founder of Prime Prospect B2B. Lets connect on LinkedIn: https://www.linkedin.com/in/muhammad-naveed-lead-generation-executive/
