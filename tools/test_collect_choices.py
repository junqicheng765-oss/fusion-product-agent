"""Behavioral checks for explicit multiple answers and unanswered boundaries."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parents[1] / 'package/skills/fusion-product-agent/scripts/collect_choices.py'
spec = importlib.util.spec_from_file_location('collect_choices', SCRIPT)
collector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collector)


class ChoiceTests(unittest.TestCase):
    def setUp(self):
        self.payload = {'title': 'Feedback', 'question': 'Choose all that apply', 'options': [
            {'id': 'flow', 'label': 'Flow'}, {'id': 'copy', 'label': 'Copy'},
            {'id': 'none', 'label': 'No issues', 'exclusive': True}]}

    def test_multiple_choices_and_text_survive_without_truncation(self):
        answer = collector.validate_answer(self.payload, {'selected_ids': ['flow', 'copy'], 'additional_text': 'Keep existing choices'})
        self.assertEqual(answer, {'selected_ids': ['flow', 'copy'], 'selected_labels': ['Flow', 'Copy'], 'additional_text': 'Keep existing choices'})

    def test_unknown_and_duplicate_choices_are_not_adopted(self):
        for selected in (['unknown'], ['flow', 'flow'], 'flow', [None]):
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                collector.validate_answer(self.payload, {'selected_ids': selected})

    def test_exclusive_choice_must_stand_alone(self):
        with self.assertRaises(ValueError):
            collector.validate_answer(self.payload, {'selected_ids': ['none', 'copy']})
        self.assertEqual(collector.validate_answer(self.payload, {'selected_ids': ['none']})['selected_ids'], ['none'])

    def test_unselected_empty_is_not_an_answer_by_default(self):
        with self.assertRaises(ValueError):
            collector.validate_answer(self.payload, {'selected_ids': []})

    def test_free_description_can_express_an_unlisted_answer(self):
        self.assertEqual(collector.validate_answer(self.payload, {'selected_ids': [], 'additional_text': 'Different issue'})['additional_text'], 'Different issue')
        self.payload['allow_text'] = False
        with self.assertRaises(ValueError):
            collector.validate_answer(self.payload, {'selected_ids': [], 'additional_text': 'Different issue'})

    def test_explicit_zero_and_selection_limit(self):
        self.payload.update(min_choices=0, max_choices=1)
        self.assertEqual(collector.validate_answer(self.payload, {'selected_ids': []})['selected_ids'], [])
        with self.assertRaises(ValueError):
            collector.validate_answer(self.payload, {'selected_ids': ['flow', 'copy']})

    def test_invalid_question_is_rejected_before_serving(self):
        variants = [None, {}, {**self.payload, 'min_choices': True}, {**self.payload, 'max_choices': 4},
                    {**self.payload, 'options': [self.payload['options'][0]] * 2}]
        for payload in variants:
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                collector.validate_payload(payload)
        self.assertEqual(collector.validate_payload(copy.deepcopy(self.payload)), self.payload)

    def test_actual_timeout_exits_without_an_answer(self):
        with tempfile.TemporaryDirectory() as tmp:
            payload = Path(tmp) / 'question.json'
            payload.write_text(json.dumps(self.payload), encoding='utf-8')
            result = subprocess.run([sys.executable, str(SCRIPT), '--payload', str(payload), '--timeout', '0.05'], capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn('QUESTION_URL:', result.stdout)
        self.assertNotIn('ANSWER:', result.stdout)
        self.assertIn('UNANSWERED:', result.stdout)


if __name__ == '__main__':
    unittest.main()
