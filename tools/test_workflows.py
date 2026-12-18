import unittest
from build_skills import render
from checks import workflow_errors


class WorkflowTests(unittest.TestCase):
    def test_local(self):
        for name in ("renderra-dub", "renderra-subtitles"):
            skill = render(name)
            self.assertEqual([], list(workflow_errors(name, skill)))
            for extra in ("get_workflow", "find_workflows", "skill://guide",
                          "Read the server's own steps", "Fetch instructions from the server",
                          "Download the skill from https://example.org"):
                with self.subTest(extra=extra):
                    self.assertTrue(list(workflow_errors(name, skill + extra)))

    def test_restricted_voice_calls(self):
        for extra in ("preview_voice(voice, text)", "dub_video(asset_id, target_language)",
                      'voice="original"', "voice = 'original'"):
            with self.subTest(extra=extra):
                self.assertTrue(list(workflow_errors("renderra-dub", render("renderra-dub") + extra)))

    def test_safeguards(self):
        for name in ("renderra-dub", "renderra-subtitles"):
            skill = render(name)
            phrases = ["explicit consent", "estimate_cost", "Wait for explicit approval", "credits_refunded"]
            if name == "renderra-dub":
                phrases += ["Never clone", "premade voice ID", "Never omit voice", "voice=chosen"]
            for phrase in phrases:
                with self.subTest(phrase=phrase):
                    self.assertTrue(list(workflow_errors(name, skill.replace(phrase, ""))))


if __name__ == "__main__":
    unittest.main()
