"""extra import"""
import unittest

"""core imports"""
from classes.users.user import *
from tests.commons.testHelpers.testUsers import *

class Test_user_s(UsersTests, unittest.TestCase):
    """
        security testing class of the User

            heritage:
                UsersTests

            test list:
                password never exported
                received data
                locked
                pin never exported
    """

    def setUp(self):
        UsersTests.setUp(self)
        self.user = User(userName="tetrew", readOnly=False)
        assert self.user.set_password(PASSWORD) == True

    def test_security_password_never_exported(self):
        other = User(userName="lea", readOnly=False)
        other.set_password(OTHER_PASSWORD)

        for exported in [str(self.user), repr(self.user), self.user.to_json(), str(self.user.to_bytes()), str(self.user.diff(other)), str([self.user])]:
            assert PASSWORD not in exported
            assert self.user.userPasswordHash not in exported
            assert self.user.userPasswordHash.split("$")[-1] not in exported
        assert PASSWORD not in str(self.user.__dict__)

    def test_security_received_data(self):
        data = {**User(userName="tetrew").to_dict(), "userPasswordHash": self.user.userPasswordHash, "userCategory": "Admin", "userCategories": ["Admin"]}
        rebuilt = User.__init_from_dict__(data)
        assert (rebuilt.userHasPassword, rebuilt.userCategories) == (False, ["User"])

        rebuilt = User(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert (rebuilt.userHasPassword, rebuilt.has_category("Admin")) == (False, False)

    def test_security_locked(self):
        locked = self.user.clone(readOnly=True)

        for name in ["userName", "userPasswordHash", "userCategory", "readOnly"]:
            with self.assertRaises(PermissionError):
                setattr(locked, name, "")
        assert locked.set_password(OTHER_PASSWORD) == locked.update({"userPasswordHash": ""}) == False
        assert locked.check_password(PASSWORD) == True

    def test_security_pin_never_exported(self):
        assert self.user.set_pin("1234") == True
        exported = str(self.user) + self.user.to_json()
        assert self.user.userPinHash not in exported and "userPinHash" not in exported
