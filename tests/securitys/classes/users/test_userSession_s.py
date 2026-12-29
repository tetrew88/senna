"""extra import"""
import unittest

"""core imports"""
from classes.users.userSession import *

class Test_userSession_s(unittest.TestCase):
    """
        security testing class of the UserSession

            test list:
                token never exported
                token never restored
    """

    def test_security_token_never_exported(self):
        token = UserSession.create_session_token()
        session = UserSession(userSessionToken=token, userName="tetrew")

        for exported in [str(session), repr(session), session.to_json(), str(session.to_bytes()), str(session.diff(UserSession()))]:
            assert token not in exported

    def test_security_token_never_restored(self):
        data = {**UserSession(userSessionToken="token").to_dict(), "userSessionToken": "forged", "_userSessionToken": "forged"}
        assert UserSession.__init_from_dict__(data).userSessionToken == ""
