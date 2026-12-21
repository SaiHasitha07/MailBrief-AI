"""Offline checks. Run from the project root with python -m unittest discover -s tests -v."""
import base64
import io
import json
import unittest
from contextlib import redirect_stdout
from email.message import EmailMessage
from unittest.mock import Mock, patch

import agent


def encode(message):
    return base64.urlsafe_b64encode(message.as_bytes()).decode().rstrip("=")


class MailBriefTests(unittest.TestCase):
    def setUp(self):
        self.cfg = dict(my_email="reader@example.org", watched_senders=[],
                        keywords=[], skip_subjects=["Old digest"],
                        summarization_style="short", max_emails=20)
        self.mail = dict(sender="HR <jobs@example.org>", subject="Interview",
                         body="Please confirm by Monday.")

    def test_config_limits(self):
        for limit in (1, 500):
            agent.validate(dict(self.cfg, max_emails=limit))
        for limit in (0, 501, True, "10"):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                agent.validate(dict(self.cfg, max_emails=limit))

    def test_invalid_settings(self):
        for key, value in [("my_email", "invalid"), ("keywords", [" "]),
                           ("summarization_style", "unknown")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                agent.validate({**self.cfg, key: value})

    def test_exclusions_with_empty_filters(self):
        self.assertTrue(agent.matches(self.mail, self.cfg))
        for subject in ("Re: OLD DIGEST", "MailBrief-AI Digest"):
            self.assertFalse(agent.matches(dict(self.mail, subject=subject), self.cfg))

    def test_exclusion_overrides_keyword(self):
        cfg = dict(self.cfg, keywords=["monday"])
        self.assertFalse(agent.matches(dict(self.mail, subject="Old digest"), cfg))

    def test_sender_or_keyword(self):
        for term in ("INTERVIEW", "monday"):
            cfg = dict(self.cfg, keywords=[term], watched_senders=["other.org"])
            self.assertTrue(agent.matches(self.mail, cfg))
        for sender in ("example.org", "JOBS@example.org"):
            cfg = dict(self.cfg, keywords=["invoice"], watched_senders=[sender])
            self.assertTrue(agent.matches(self.mail, cfg))
            impostor = dict(self.mail, sender="jobs@example.org.invalid")
            self.assertFalse(agent.matches(impostor, cfg))

    def test_html_only(self):
        msg = EmailMessage()
        msg.set_content("<style>hidden</style><p>Hello</p><script>ignore</script>",
                        subtype="html")
        self.assertEqual(agent.decode(encode(msg))["body"], "Hello")

    def test_plain_text_preferred_and_limited(self):
        msg = EmailMessage()
        msg.set_content("a" * 6100)
        msg.add_alternative("<p>Other version</p>", subtype="html")
        self.assertEqual(agent.decode(encode(msg))["body"], "a" * 6000)

    def test_inbox_limit(self):
        api = Mock()
        api.list.return_value.execute.return_value = {"messages": [{"id": "42"}]}
        msg = EmailMessage()
        msg.set_content("Hello")
        api.get.return_value.execute.return_value = {"raw": encode(msg)}
        self.assertEqual(list(agent.inbox(api, 5))[0]["body"], "Hello")
        api.list.assert_called_once_with(userId="me", labelIds=["INBOX"], maxResults=5)

    @patch("agent.urlopen")
    def test_summary_styles(self, request):
        instructions = set()
        for style in ("short", "bullet", "tldr", "full"):
            result = json.dumps({"summary": "Meeting", "action_items": ["Reply"]})
            request.return_value = io.BytesIO(json.dumps({"response": result}).encode())
            self.assertEqual(agent.summarize(self.mail, style), ("Meeting", ["Reply"]))
            payload = json.loads(request.call_args.args[0].data)
            self.assertEqual(payload["format"], "json")
            instructions.add(payload["system"])
        self.assertEqual(len(instructions), 4)

    @patch("agent.urlopen")
    def test_invalid_task_list(self, request):
        result = json.dumps({"summary": "Meeting", "action_items": "Reply"})
        request.return_value = io.BytesIO(json.dumps({"response": result}).encode())
        with self.assertRaises(ValueError):
            agent.summarize(self.mail, "short")

    def test_failure_does_not_hide_next_message(self):
        summarize = Mock(side_effect=[TimeoutError(), ("Meeting", ["Reply"])])
        report = agent.digest([self.mail, dict(self.mail, subject="Update")],
                              self.cfg, summarize)
        self.assertIn("Summary unavailable", report)
        self.assertIn("Update", report)
        self.assertIn("Reply", report)

    def test_no_matches(self):
        summarize = Mock()
        cfg = dict(self.cfg, keywords=["invoice"])
        self.assertEqual(agent.digest([self.mail], cfg, summarize), "")
        summarize.assert_not_called()

    def test_send_requires_confirmation(self):
        api = Mock()
        with patch("builtins.input", side_effect=["", "n", "y"]), redirect_stdout(io.StringIO()):
            for _ in range(2):
                agent.send(api, self.cfg["my_email"], "Report")
                api.send.assert_not_called()
            agent.send(api, self.cfg["my_email"], "Report")
        api.send.assert_called_once()
        api.send.return_value.execute.assert_called_once()
        raw = api.send.call_args.kwargs["body"]["raw"]
        message = base64.urlsafe_b64decode(raw)
        self.assertIn(b"To: reader@example.org", message)
        self.assertIn(b"Report", message)


if __name__ == "__main__":
    unittest.main()
