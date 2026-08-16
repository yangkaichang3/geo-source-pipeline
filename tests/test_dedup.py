import unittest

from geo_source_pipeline.dedup import group_citations
from geo_source_pipeline.models import Citation


class DedupTests(unittest.TestCase):
    def test_occurrences_merge_by_canonical_url(self):
        citations = [
            Citation("A", "q1", "https://www.example.com/story?utm_source=a"),
            Citation("B", "q2", "http://example.com/story#top"),
        ]
        groups = group_citations(citations)
        self.assertEqual(len(groups), 1)
        self.assertEqual(len(groups[0].occurrences), 2)


if __name__ == "__main__":
    unittest.main()
