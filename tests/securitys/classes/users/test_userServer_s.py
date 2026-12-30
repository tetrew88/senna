"""extra import"""
import unittest

"""core imports"""
from classes.users.userServer import *
from tests.commons.testHelpers.testUsers import *

class Test_userServer_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserServer

            heritage:
                UsersTests

            test list:
                network can not manage the accounts
                address of the screen
                password never in the events of the network
    """

    def test_security_network_can_not_manage_the_accounts(self):
        server = UserServer(readOnly=False)
        server._userIdentifier = UserManager(readOnly=False)
        assert server._userIdentifier.open(self.create_storage()) == True

        for action in ["createUser", "create_user", "create_first_administrator", "removeUser", "set_user_category", "reset_password", "get_users", "__init__", None, 1]:
            assert server.get_answer("media", action, {"userName": "thief", "password": PASSWORD, "newPassword": PASSWORD, "userCategory": "Admin"}) is None
        assert server._userIdentifier.get_users() == []

    def test_security_address_of_the_screen(self):
        # a program of the network can not say that it is the screen of homeAutomationSystem
        server = UserServer(readOnly=False)
        server._userIdentifier = self.create_manager()

        for index in range(5):
            assert server.get_answer("", "login", {"userName": "lea", "password": "wrong password", "userAddress": "", "stayConnected": False}) == False
        assert server._userIdentifier.get_waiting_time("lea") == 0

    def test_security_password_never_in_the_events_of_the_network(self):
        events = []
        manager = self.create_manager()
        self.start_network(manager)
        self.networkServer.on_event = events.append
        self.networkClient.on_event = events.append
        userClient = UserClient(readOnly=False)
        assert userClient.start(self.networkClient) == True
        self.networkClient.on_message = userClient.receive_message
        session = userClient.login("tetrew", PASSWORD)
        assert session != False
        assert len(events) > 0
        content = "".join(str(event) + event.to_json() for event in events)

        for secret in [PASSWORD, session.userSessionToken]:
            assert secret not in content
