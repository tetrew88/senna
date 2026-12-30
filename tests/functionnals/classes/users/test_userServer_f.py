"""extra import"""
import unittest

"""core imports"""
from classes.users.userServer import *
from tests.commons.testHelpers.testUsers import *

class Test_userServer_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserServer

            heritage:
                UsersTests

            test list:
                two programs
    """

    def test_scenario_two_programs(self):
        manager = self.create_manager()
        userServer, media = self.start_network(manager)
        other = UserClient(readOnly=False)

        class OtherClient(NetworkClient):
            def on_message(self, message):
                other.receive_message(message)

        client = OtherClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem", networkClientServerPort=self.networkServer.networkServerListenedPort, readOnly=False)
        assert client.start(NETWORK_KEY) == client.wait_connection(10) == other.start(client) == True
        self.addCleanup(client.stop)

        # login on a computer, the same session on the other one
        token = media.login("tetrew", PASSWORD).userSessionToken
        assert other.check_session(token).userName == "tetrew"

        # the errors of a computer do not block the other one
        for index in range(5):
            assert other.login("lea", PASSWORD) == False
        assert (other.get_waiting_time("lea") > 0, media.get_waiting_time("lea")) == (True, 0)
        assert media.login("lea", OTHER_PASSWORD) != False
