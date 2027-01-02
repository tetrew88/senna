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
                rights by the network
                lock by the network
                pin by the network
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

    def test_scenario_rights_by_the_network(self):
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)
        token = userClient.login("lea", OTHER_PASSWORD, "phone").userSessionToken
        assert (userClient.is_allowed(token, "controlLights"), userClient.is_allowed(token, "openDoors")) == (True, False)

        # changed on homeAutomationSystem: the other computers know it at the next check
        assert manager.set_user_right("lea", "openDoors", "allowed") == manager.set_user_right("lea", "controlLights", "refused") == True
        assert (userClient.check_right(token, "controlLights"), userClient.check_right(token, "openDoors")) == (False, True)
        assert manager.remove_user("lea") == True
        assert userClient.check_right(token, "openDoors") == False

    def test_scenario_lock_by_the_network(self):
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)
        token = userClient.login("lea", OTHER_PASSWORD, "phone").userSessionToken
        assert userClient.lock_session(token) == True
        assert (userClient.check_session(token).userSessionIsLocked, userClient.is_allowed(token, "controlLights")) == (True, False)
        assert userClient.unlock_session(token, "wrong password") == False
        session = userClient.unlock_session(token, OTHER_PASSWORD)
        assert (session.userSessionToken, session.userSessionIsLocked) == (token, False)

    def test_scenario_pin_by_the_network(self):
        manager = self.create_manager()
        userServer, userClient = self.start_network(manager)
        token = userClient.login("lea", OTHER_PASSWORD, "phone").userSessionToken
        assert userClient.can_use_pin(token) == userClient.change_pin(token, "wrong password", "1234") == False
        assert userClient.change_pin(token, OTHER_PASSWORD, "1234") == userClient.can_use_pin(token) == userClient.lock_session(token) == True
        assert userClient.unlock_session_with_pin(token, "4321") == False
        assert userClient.unlock_session_with_pin(token, "1234").userSessionIsLocked == False
        assert (userClient.remove_pin(token), userClient.remove_pin(token)) == (True, False)
