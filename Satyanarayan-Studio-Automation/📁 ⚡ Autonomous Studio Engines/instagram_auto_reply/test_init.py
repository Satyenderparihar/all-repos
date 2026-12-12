#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test suite for Instagram Auto-Reply Engine."""
import unittest
from instagram_auto_reply import match_keyword

class TestAutoReply(unittest.TestCase):
    def test_contains_match(self):
        keywords = ["LINK", "GUIDE", "FREE"]
        self.assertEqual(match_keyword("Send me the LINK please", keywords, "contains"), "LINK")
        self.assertEqual(match_keyword("I want the guide", keywords, "contains"), "GUIDE")
        self.assertIsNone(match_keyword("Hello there", keywords, "contains"))

    def test_exact_match(self):
        keywords = ["LINK"]
        self.assertEqual(match_keyword("LINK", keywords, "exact"), "LINK")
        self.assertIsNone(match_keyword("send link", keywords, "exact"))

if __name__ == "__main__":
    unittest.main()
