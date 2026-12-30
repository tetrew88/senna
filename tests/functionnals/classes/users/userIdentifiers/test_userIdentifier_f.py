"""extra import"""
import unittest

"""core imports"""
from classes.users.userIdentifiers.userIdentifier import *
from tests.commons.testHelpers.testUsers import *

class Test_userIdentifier_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserIdentifier

            heritage:
                UsersTests

            test list:
                same methods
    """

    def test_scenario_same_methods(self):
        # an interface works in the same way with the accounts of this computer and with the ones of homeAutomationSystem
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)

        for identifier in [manager, userClient]:
            session = identifier.login("tetrew", PASSWORD)
            assert identifier.is_available() == True
            assert identifier.check_session(session.userSessionToken).has_category("SuperUser") == True
            assert identifier.logout(session.userSessionToken) == True
            assert identifier.check_session(session.userSessionToken) == False
