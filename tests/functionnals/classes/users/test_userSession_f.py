"""extra import"""
from freezegun import freeze_time
import unittest

"""core imports"""
from classes.users.userSession import *

class Test_userSession_f(unittest.TestCase):
    """
        functional testing class of the UserSession

            test list:
                expiration
    """

    def test_scenario_expiration(self):
        with freeze_time("2026-12-29 10:00:00"):
            session = UserSession(userSessionToken="token", userName="tetrew", timeToLive=3600)
            rebuilt = UserSession.__init_from_dict__(session.to_dict())
        with freeze_time("2026-12-29 10:59:00"):
            assert (session.isExpired, rebuilt.isExpired) == (False, False)
        with freeze_time("2026-12-29 11:01:00"):
            assert (session.isExpired, rebuilt.isExpired) == (True, True)
