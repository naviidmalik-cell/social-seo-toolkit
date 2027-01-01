"""Tests for the core caption, hashtag and timing rules.

These tests use only the Python standard library. The optional keyword
and sentiment commands import their packages lazily, so the core rules
can be tested without installing anything.
"""

import unittest

from social_seo import (
    build_hashtags,
    check_caption,
    convert_timing,
    format_time,
    readability,
)


class CaptionRulesTest(unittest.TestCase):
    def test_linkedin_uses_lets_connect_cta(self):
        problems, warnings = check_caption(
            "linkedin",
            "SaaS explainer video that shows the product clearly.\n"
            "Lets connect. #SaaSMarketing #ExplainerVideo #B2BSaaS",
            keyword="SaaS explainer video",
        )
        self.assertEqual(problems, [])
        self.assertEqual(warnings, [])

    def test_linkedin_dm_brand_is_not_the_cta(self):
        problems, warnings = check_caption(
            "linkedin", "A clear product story. DM BRAND")
        self.assertEqual(problems, [])
        self.assertIn("CTA missing. Expected: Lets connect", warnings)

    def test_instagram_hashtag_cap_is_enforced(self):
        caption = (
            "Dashboard design for busy teams. DM BRAND "
            "#One #Two #Three #Four #Five #Six"
        )
        problems, warnings = check_caption("instagram", caption)
        self.assertTrue(any("over instagram cap of 5" in item
                            for item in problems))
        self.assertEqual(warnings, [])

    def test_duplicate_hashtags_are_rejected(self):
        caption = "Brand identity work. DM BRAND #Branding #branding"
        problems, _warnings = check_caption("instagram", caption)
        self.assertIn("Duplicate hashtags found.", problems)

    def test_unknown_platform_has_a_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Unknown platform"):
            check_caption("myspace", "Hello")


class HashtagBuilderTest(unittest.TestCase):
    def test_output_respects_cap_and_has_no_duplicates(self):
        for pillar in ("saas", "branding", "dashboard", "medspa", "buyer"):
            for platform, cap in (("instagram", 5), ("linkedin", 3),
                                  ("youtube", 3)):
                for seed in range(12):
                    tags = build_hashtags(pillar, platform, seed)
                    self.assertLessEqual(len(tags), cap)
                    lowered = [tag.lower() for tag in tags]
                    self.assertEqual(len(lowered), len(set(lowered)))

    def test_unknown_pillar_has_a_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Unknown pillar"):
            build_hashtags("unknown", "instagram")


class TimingTest(unittest.TestCase):
    def test_winter_new_york_slot_converts_to_pkt(self):
        _local, pkt = convert_timing(
            "2026-12-29", "12:00", "America/New_York")
        self.assertEqual(format_time(pkt),
                         "Tuesday 2026-12-29 10:00 PM PKT")

    def test_summer_daylight_saving_is_handled(self):
        _local, pkt = convert_timing(
            "2026-07-01", "12:00", "America/New_York")
        self.assertEqual(format_time(pkt),
                         "Wednesday 2026-07-01 09:00 PM PKT")


class ReadabilityTest(unittest.TestCase):
    def test_readability_counts_words_and_sentences(self):
        result = readability("One clear point. One clear next step.")
        self.assertEqual(result["words"], 7)
        self.assertEqual(result["sentences"], 2)


if __name__ == "__main__":
    unittest.main()
