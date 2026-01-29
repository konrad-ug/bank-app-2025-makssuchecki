from src.account_registry import AccountRegistry
from src.personal_account import PersonalAccount
import pytest

class TestAccountRegistry:
    @pytest.fixture()
    def registry(self):
        return AccountRegistry()

    def test_add_and_search(self, registry: AccountRegistry):
        account = PersonalAccount("John", "Doe", "12532632532")
        registry.add_account(account)
        get_account = registry.search_account_pesel("12532632532")
        assert get_account == account

    def test_add_and_search_not_found(self, registry: AccountRegistry):
        get_account = registry.search_account_pesel("12532632532")
        assert get_account is None

    def test_get_all_accounts(self, registry: AccountRegistry):
        account1 = PersonalAccount("John", "Doe", "12532632532")
        account2 = PersonalAccount("Jane", "Day", "99887766553")
        registry.add_account(account1)
        registry.add_account(account2)
        all_accounts = registry.get_all_accounts()
        assert all_accounts == [account1, account2]

    def test_accounts_count(self, registry: AccountRegistry):
        account1 = PersonalAccount("John", "Doe", "12532632532")
        account2 = PersonalAccount("Jane", "Day", "99887766553")
        registry.add_account(account1)
        registry.add_account(account2)
        count_accounts = registry.count_accounts()
        assert count_accounts == 2
    def test_delete_existing_account(self, registry: AccountRegistry):
        account = PersonalAccount("John", "Doe", "12532632532")
        registry.add_account(account)

        result = registry.delete_account("12532632532")

        assert result is True
        assert registry.count_accounts() == 0


    def test_delete_non_existing_account(self, registry: AccountRegistry):
        account = PersonalAccount("John", "Doe", "12532632532")
        registry.add_account(account)

        result = registry.delete_account("99887766553")

        assert result is False
        assert registry.count_accounts() == 1


    def test_clear_registry(self, registry: AccountRegistry):
        account1 = PersonalAccount("John", "Doe", "12532632532")
        account2 = PersonalAccount("Jane", "Day", "99887766553")

        registry.add_account(account1)
        registry.add_account(account2)

        registry.clear()

        assert registry.count_accounts() == 0
        assert registry.get_all_accounts() == []