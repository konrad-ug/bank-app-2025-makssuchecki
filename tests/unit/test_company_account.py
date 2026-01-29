from pytest_mock import MockFixture
from src.company_account import CompanyAccount
import pytest

class TestCompanyAccount:
    @pytest.fixture
    def mf_active(self, mocker: MockFixture):
        mock = mocker.patch("src.company_account.requests.get")
        mock.return_value.status_code = 200
        mock.return_value.json.return_value = {
            "result": {"subject": {"statusVat": "Czynny"}}
        }
        return mock
    @pytest.fixture
    def make_company_account(self, mf_active):
        def make(name, nip):
            return CompanyAccount(name, nip)
        return make
    @pytest.mark.parametrize(
        "name, nip, expected",
        [
            ("metalex", "99999", "Invalid"),
            ("firmex", "444444444444444", "Invalid"),
            ("budix", "", "Invalid"),
            ("budix", "ewfwfe", "Invalid"),
        ]
    )
    def test_nip(self, make_company_account, name, nip, expected):
        account = make_company_account(name, nip)
        assert account.nip == expected

    def test_company_account_creation(self, make_company_account):
        account = make_company_account("Tech Solutions", "8461627562")

        assert account.company_name == "Tech Solutions"
        assert account.balance == 0.0
        assert account.nip == "8461627562"
        
    def test_company_account_raises_error_when_not_registered(self, mocker: MockFixture):
        mock = mocker.patch("src.company_account.requests.get")
        mock.return_value.status_code = 200
        mock.return_value.json.return_value = {
            "result": {"subject": {"statusVat": "Zwolniony"}}
        }

        with pytest.raises(ValueError, match="Company not registered"):
            CompanyAccount("Fake Corp", "8461627562")
            
    def test_mf_api_error(self, mocker):
        mock = mocker.patch("src.company_account.requests.get")
        mock.return_value.status_code = 500

        acc = CompanyAccount.__new__(CompanyAccount)
        assert acc.is_nip_active_MF_registry("8461627562") is False