import unittest

from geo_source_pipeline.normalize import canonicalize_url


class NormalizeTests(unittest.TestCase):
    def test_tracking_and_fragment_are_removed(self):
        value = canonicalize_url(
            "http://www.Example.com/path/?b=2&utm_source=ai&a=1#section"
        )
        self.assertEqual(value, "https://example.com/path?a=1&b=2")

    def test_non_tracking_query_is_preserved_and_sorted(self):
        value = canonicalize_url("https://example.net/page?z=9&a=1")
        self.assertEqual(value, "https://example.net/page?a=1&z=9")


if __name__ == "__main__":
    unittest.main()
