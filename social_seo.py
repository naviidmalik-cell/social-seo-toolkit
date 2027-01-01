#!/usr/bin/env python3
"""Social SEO toolkit for Prime Prospect B2B growth work.

Licence clean, own code. No scraping, no platform automation, no fake
engagement. Works only on our own captions, scripts and comment exports.

Commands:
  qc        Check a caption against platform rules before posting.
  hashtags  Build a rotated hashtag set from the keyword bank.
  keywords  Extract keyword phrases from a script or caption draft.
  timing    Convert an audience local slot to PKT with DST handled.
  sentiment Score comment text sentiment for weekly review.

Hard rules enforced: hashtag caps (Instagram 5, TikTok 5, Facebook 5,
LinkedIn 3, YouTube description 3), DM BRAND on Instagram, Facebook and
TikTok, comment BRAND on YouTube, Lets connect on LinkedIn, em dash ban,
keyword in first line.
"""

import argparse
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

HASHTAG_CAPS = {
    "instagram": 5,
    "tiktok": 5,
    "facebook": 5,
    "linkedin": 3,
    "youtube": 3,
}

CTA_BY_PLATFORM = {
    "instagram": "DM BRAND",
    "tiktok": "DM BRAND",
    "facebook": "DM BRAND",
    "linkedin": "Lets connect",
    "youtube": "comment BRAND",
}

HASHTAG_BANK = {
    "saas": ["#SaaSMarketing", "#ExplainerVideo", "#ProductDemo",
             "#B2BSaaS", "#MotionDesign", "#SaaSExplainer"],
    "branding": ["#BrandIdentity", "#BrandingAgency", "#VisualIdentity",
                 "#BrandStrategy", "#LogoDesign", "#BrandIdentityDesign"],
    "dashboard": ["#DashboardDesign", "#SaaSDesign", "#UXDesign",
                  "#UIDesign", "#ProductDesign", "#UIUXDesign"],
    "medspa": ["#MedSpaMarketing", "#MedicalSpa", "#AestheticsBusiness",
               "#BrandIdentity"],
    "buyer": ["#SaaSFounders", "#SmallBusinessOwners",
              "#ProductMarketing", "#RestaurantBranding",
              "#RealEstateMarketing", "#USBusiness", "#UKBusiness",
              "#CanadianBusiness"],
}

BANNED_PHRASES = [
    "comment code", "like if", "tag a founder", "follow for follow",
    "f4f", "guaranteed results", "guaranteed viral",
]


def _require_platform(platform):
    if platform not in HASHTAG_CAPS:
        choices = ", ".join(sorted(HASHTAG_CAPS))
        raise ValueError(f"Unknown platform '{platform}'. Use one of: {choices}")


def check_caption(platform, text, keyword=None):
    _require_platform(platform)
    problems = []
    warnings = []
    tags = re.findall(r"#\w+", text)
    cap = HASHTAG_CAPS[platform]
    if len(tags) > cap:
        problems.append(
            f"Hashtags {len(tags)} over {platform} cap of {cap}: {tags}")
    if len(tags) == 0 and platform != "linkedin":
        warnings.append("No hashtags. Add 3 to 5 specific tags.")
    if len(set(t.lower() for t in tags)) != len(tags):
        problems.append("Duplicate hashtags found.")
    cta = CTA_BY_PLATFORM[platform]
    if cta.lower() not in text.lower():
        warnings.append(f"CTA missing. Expected: {cta}")
    if "\u2014" in text or "\u2013" in text:
        problems.append("Em dash or en dash found. Banned, rewrite.")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            problems.append(f"Banned phrase found: {phrase}")
    first_line = text.strip().splitlines()[0] if text.strip() else ""
    if keyword and keyword.lower() not in first_line.lower():
        warnings.append(
            f"Keyword not in first line. Put '{keyword}' up front.")
    if platform == "instagram" and len(first_line) > 125:
        warnings.append("Instagram first line over 125 characters, "
                        "hook may fold.")
    if platform == "linkedin" and len(text) > 3000:
        problems.append("LinkedIn post over 3000 characters.")
    if platform == "youtube" and len(first_line) > 100:
        warnings.append("YouTube title line over 100 characters.")
    return problems, warnings


def _add_unique(picked, tag):
    if tag.lower() not in {item.lower() for item in picked}:
        picked.append(tag)
        return True
    return False


def build_hashtags(pillar, platform, seed=0):
    """Return a rotated, duplicate free hashtag set within the cap.

    The set keeps room for one buyer tag, then fills any remaining space
    from the pillar pool. Duplicate tags in a bank can never repeat in
    the output.
    """
    _require_platform(platform)
    if pillar not in HASHTAG_BANK:
        choices = ", ".join(sorted(HASHTAG_BANK))
        raise ValueError(f"Unknown pillar '{pillar}'. Use one of: {choices}")
    cap = HASHTAG_CAPS[platform]
    pool = HASHTAG_BANK[pillar]
    buyer = HASHTAG_BANK["buyer"]
    pool_start = seed % len(pool)
    rotated_pool = pool[pool_start:] + pool[:pool_start]
    buyer_start = seed % len(buyer)
    rotated_buyer = buyer[buyer_start:] + buyer[:buyer_start]

    picked = []
    for tag in rotated_pool:
        if len(picked) >= max(cap - 1, 1):
            break
        _add_unique(picked, tag)
    for tag in rotated_buyer:
        if len(picked) >= cap:
            break
        if _add_unique(picked, tag):
            break
    for tag in rotated_pool + rotated_buyer:
        if len(picked) >= cap:
            break
        _add_unique(picked, tag)
    return picked[:cap]


STOPWORDS = set(
    "a an the and or but if then else for of on in at to from by with "
    "without within into over under is are was were be been being am do "
    "does did have has had will would can could should may might must "
    "i you he she it we they me him her us them my your his its our "
    "their this that these those as so than too very just not no yes "
    "what which who whom when where why how all any both each few more "
    "most other some such only own same s t don now".split())


def extract_keywords(text, top=10):
    from rake_nltk import Rake
    rake = Rake(
        stopwords=STOPWORDS, min_length=1, max_length=4,
        sentence_tokenizer=lambda t: re.split(r"[.!?\n]+", t),
        word_tokenizer=lambda t: re.findall(r"[A-Za-z0-9']+", t))
    rake.extract_keywords_from_text(text)
    return rake.get_ranked_phrases_with_scores()[:top]


def readability(text):
    words = re.findall(r"[A-Za-z0-9']+", text)
    sentences = [s for s in re.split(r"[.!?\n]+", text) if s.strip()]
    avg = round(len(words) / max(len(sentences), 1), 1)
    return {"words": len(words), "sentences": len(sentences),
            "avg_words_per_sentence": avg}


def sentiment(text):
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    return SentimentIntensityAnalyzer().polarity_scores(text)


def convert_timing(date_str, time_str, zone_name):
    naive = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
    local = naive.replace(tzinfo=ZoneInfo(zone_name))
    pkt = local.astimezone(ZoneInfo("Asia/Karachi"))
    return local, pkt


def format_time(value):
    """Format a datetime with AM or PM, for example 10:00 PM PKT."""
    return value.strftime("%A %Y-%m-%d %I:%M %p %Z")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("qc")
    p.add_argument("--platform", required=True, choices=HASHTAG_CAPS)
    p.add_argument("--keyword", default=None)
    p.add_argument("text")

    p = sub.add_parser("hashtags")
    p.add_argument("--pillar", required=True, choices=HASHTAG_BANK)
    p.add_argument("--platform", required=True, choices=HASHTAG_CAPS)
    p.add_argument("--seed", type=int, default=0)

    p = sub.add_parser("keywords")
    p.add_argument("text")

    p = sub.add_parser("timing")
    p.add_argument("--date", required=True, help="YYYY-MM-DD")
    p.add_argument("--time", required=True, help="HH:MM audience local")
    p.add_argument("--zone", required=True,
                   help="IANA zone, for example America/New_York")

    p = sub.add_parser("sentiment")
    p.add_argument("text")

    args = parser.parse_args()

    if args.cmd == "qc":
        problems, warnings = check_caption(args.platform, args.text,
                                           args.keyword)
        for item in problems:
            print(f"FAIL: {item}")
        for item in warnings:
            print(f"WARN: {item}")
        if not problems and not warnings:
            print("PASS: caption is clean for", args.platform)
        sys.exit(1 if problems else 0)
    elif args.cmd == "hashtags":
        print(" ".join(build_hashtags(args.pillar, args.platform,
                                      args.seed)))
    elif args.cmd == "keywords":
        for score, phrase in extract_keywords(args.text):
            print(f"{score:.1f}  {phrase}")
        print(readability(args.text))
    elif args.cmd == "timing":
        local, pkt = convert_timing(args.date, args.time, args.zone)
        print(f"Audience: {format_time(local)}")
        print(f"Pakistan: {format_time(pkt)}")
    elif args.cmd == "sentiment":
        print(sentiment(args.text))


if __name__ == "__main__":
    main()
