from src.smtp.smtp import SMTPClient

class TestSMTP:
    def test_smtp_default_return_false(self):
        smtp = SMTPClient()
        result = smtp.send("text", "test@email.com")
        assert result is False

