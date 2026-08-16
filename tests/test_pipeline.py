import tempfile
import unittest
from pathlib import Path

from geo_source_pipeline.pipeline import run_pipeline
from geo_source_pipeline.report import write_outputs


ROOT = Path(__file__).resolve().parents[1]


class PipelineTests(unittest.TestCase):
    def test_fixture_demo_runs_and_checkpoint_resumes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            checkpoint = Path(temp_dir) / "checkpoint.json"
            args = (
                ROOT / "examples/citations.json",
                ROOT / "examples/fixture-map.json",
                ROOT / "examples/html",
                checkpoint,
            )
            first = run_pipeline(*args)
            second = run_pipeline(*args)
            self.assertEqual(first, second)
            self.assertEqual(first["citation_count"], 4)
            self.assertEqual(first["unique_source_count"], 3)
            self.assertTrue(all(item["status"] == "ok" for item in first["sources"]))

            json_path, markdown_path = write_outputs(first, Path(temp_dir) / "out")
            self.assertTrue(json_path.exists())
            self.assertIn("Interpretation boundary", markdown_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
