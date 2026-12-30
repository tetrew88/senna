"""extra import"""
import unittest

"""core imports"""
from classes.users.userIdentifiers.userClient import *
from tests.commons.testHelpers.testUsers import *

class Test_userClient_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserClient

            heritage:
                UsersTests

            test list:
                forged answer
                secrets never exported
    """

    def test_security_forged_answer(self):
        session = UserSession(userSessionToken="token", userName="thief", userCategories=["Admin"])
        client = UserClient(readOnly=False)
        assert client.read_session({"session": {**session.to_dict(), "userSessionFingerprint": "bad"}, "token": "token"}) == False

    def test_security_secrets_never_exported(self):
        userServer, userClient = self.start_network(self.create_manager())
        session = userClient.login("tetrew", PASSWORD)

        for exported in [str(userClient), userClient.to_json(), str(userClient.__dict__)]:
            for secret in [PASSWORD, session.userSessionToken]:
                assert secret not in exported
