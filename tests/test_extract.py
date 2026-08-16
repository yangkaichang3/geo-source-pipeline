import unittest

from geo_source_pipeline.extract import extract_main_text


class ExtractTests(unittest.TestCase):
    def test_main_content_is_preferred(self):
        html = "<html><body><nav>Skip me</nav><main><h1>Keep</h1><p>Useful text.</p></main></body></html>"
        text = extract_main_text(html)
        self.assertIn("Keep", text)
        self.assertIn("Useful text.", text)
        self.assertNotIn("Skip me", text)


if __name__ == "__main__":
    unittest.main()
