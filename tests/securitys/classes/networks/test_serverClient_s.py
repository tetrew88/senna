"""extra import"""
import threading
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import FailedReceiveMessage
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientDiffChecked import ServerClientDiffChecked
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientConnected import ServerClientConnected
from classes.networks.serverClient import *
from tests.commons.testHelpers.testClients import *

class Test_serverClient_s(NetworkServerTests, unittest.TestCase):
    """
        security testing class of the ServerClient

            heritage:
                NetworkServerTests

            test list:
                a program without the secret key is never known
                the address is never in an event or in a text
                the address is hidden in a comparison
                a name can not write a false line in a log
                a locked class does not change
                a client which connects many times at the same time
    """

    def setUp(self):
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server()
        assert self.server.start(self.secretKey) == True

    def test_security_client_without_the_key(self):
        client = self.create_client(self.server, identify=False)
        client.secretKey = Message.create_secret_key()
        client.send(client.create_message(CLIENT_IDENTIFICATION_SUBJECT))
        self.wait_event(self.server, FailedReceiveMessage)

        assert self.server.get_client("kitchen") is None
        assert self.server.get_clients() == []

    def test_security_address(self):
        self.create_client(self.server)
        client = self.server.get_client("kitchen")
        assert client.serverClientAddress == "127.0.0.1"
        event = ServerClientConnected(readOnly=False)
        assert event.set_target_from_serverClient(client) == True

        for text in (str(client), repr(client), str(event), event.to_json()):
            assert "127.0.0.1" not in text

    def test_security_addresses_in_a_comparison(self):
        event = ServerClientDiffChecked(readOnly=False)
        assert event.compare_instances(ServerClient(serverClientAddress="198.51.100.7"), ServerClient(serverClientAddress="198.51.100.8")) == True
        assert event.isEqual == False
        assert event.differences["serverClientAddress"] == {"old": "hidden", "new": "hidden"}
        assert "198.51.100" not in event.to_json()

    def test_security_name_on_several_lines(self):
        client = ServerClient(serverClientName="kitchen", readOnly=False)

        for name in ("kitchen\nERROR false line", "kitchen\r", "a" * 101):
            with self.assertRaises(TypeError):
                client.serverClientName = name
        assert client.serverClientName == "kitchen"

    def test_security_locked_class(self):
        client = ServerClient(serverClientName="kitchen")
        assert client.set_connected("192.0.2.1") == False
        assert client.update({"serverClientName": "garage"}) == False

        with self.assertRaises(PermissionError):
            client.serverClientIsConnected = True
        assert (client.serverClientName, client.serverClientIsConnected) == ("kitchen", False)

    def test_security_many_connections_at_the_same_time(self):
        clients = [self.create_client(self.server, identify=False) for number in range(8)]
        works = [threading.Thread(target=client.identify) for client in clients]

        for work in works:
            work.start()
        for work in works:
            work.join(20)

        # only one connection stays: its informations are the good ones
        assert self.wait_until(lambda: len(self.server._clients) == 1) == True
        assert len(self.server.get_clients()) == 1
        assert self.server.get_client("kitchen").serverClientIsConnected == True

        for client in clients:
            client.close()
        assert self.wait_until(lambda: self.server.get_client("kitchen").serverClientIsConnected == False) == True
        assert self.server.is_client_connected("kitchen") == False
