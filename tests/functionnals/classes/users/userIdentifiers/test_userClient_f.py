"""extra import"""
import unittest

"""core imports"""
from classes.users.userIdentifiers.userClient import *
from tests.commons.testHelpers.testUsers import *

class Test_userClient_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserClient

            heritage:
                UsersTests

            test list:
                login by the network
                server stopped
    """

    def test_scenario_login_by_the_network(self):
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)
        session = userClient.login("lea", OTHER_PASSWORD, "192.168.1.20", True)
        assert (session.userName, session.userCategory, session.userAddress) == ("lea", "Invited", "media:192.168.1.20")
        assert userClient.change_password(session.userSessionToken, OTHER_PASSWORD, PASSWORD) == True
        assert userClient.login("lea", OTHER_PASSWORD) == False
        assert userClient.logout(session.userSessionToken) == True
        assert userClient.logout(session.userSessionToken) == False

    def test_scenario_server_stopped(self):
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)
        assert self.networkClient.stop() == True
        assert userClient.is_available() == userClient.login("tetrew", PASSWORD) == False
