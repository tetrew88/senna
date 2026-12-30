"""extra import"""
import os
import tempfile
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import FailedReceiveMessage
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import InvalidMessageSignature
from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import MessageAlreadyReceived
from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import MessageRefused
from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import MessageTooOld
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import FailedConnectNetworkClient
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientDiffChecked import NetworkClientDiffChecked
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import NetworkClientConnected
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import NetworkClientDisconnected
from tests.commons.testHelpers.testClients import *

class Test_networkClient_s(NetworkClientTests, unittest.TestCase):
    """
        security testing class of the NetworkClient

            test scenarios:
                1. A false server, without the good key, is refused and receives nothing
                2. Another program which knows the key can not take the place of the server
                3. The own messages of the client sent back to it are refused
                4. A copied message sent again is refused, also after a new connection
                5. A message copied before a restart of the client is refused after it
                6. The damaged data never stop the client
                7. The secret key and the contents are never in the saved data, the texts, the events or the log
                8. The addresses are never in the events or the log
                9. An on_event which sends messages never calls itself without end
                10. The informations of a message without good signature are not written in the event
                11. A server which is off does not fill the log
                12. A message is never readable on the network
                13. A message which is signed but not encrypted is refused
    """

    def setUp(self):
        self.use_short_delays()
        self.secretKey = Message.create_secret_key()

    def connect_to_simulated_server(self):
        """
            method used for connect a client to a simulated server (return: tuple (client, server))
        """
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        assert client.wait_connection(10) == True

        return client, server

    def test_security_false_server(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.secretKey = Message.create_secret_key()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        assert self.wait_event(client, FailedReceiveMessage).subEvent == "data not conform or other secret key"
        assert self.wait_event(client, FailedConnectNetworkClient).subEvent == "answer of the server refused"
        assert client.send_message(Message(messageSubject="openDoor")) == False
        assert self.get_events(client, NetworkClientConnected) == []
        assert self.wait_until(lambda: NetworkTool.is_connection_alive(server.connection) == False) == True

    def test_security_place_of_the_server(self):
        # another client of the network, it knows the key but it has another name
        server = self.create_simulated_server(name="garage")
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        assert self.wait_event(client, MessageRefused).subEvent == "message of another program"
        assert client.networkClientIsConnected == False
        assert client.messages == []

    def test_security_own_message_sent_back(self):
        client, server = self.connect_to_simulated_server()
        assert client.send_message(Message(messageSubject="openDoor")) == True
        copiedData = NetworkTool.receive_data(server.connection)
        assert NetworkTool.send_data(server.connection, copiedData) == True
        assert self.wait_event(client, MessageRefused).subEvent == "message for another program"
        assert client.messages == []

    def test_security_message_sent_again(self):
        client, server = self.connect_to_simulated_server()
        message = server.create_message("openDoor")
        server.send(message)
        server.send(message)
        self.wait_event(client, MessageAlreadyReceived)

        # a false server gives the copy as its answer: it does not prove that it is the server
        NetworkTool.close_connection(server.connection)
        self.wait_event(client, NetworkClientDisconnected)
        server.accept()
        server.send(message)
        self.wait_event(client, MessageAlreadyReceived, 2)
        assert len(self.get_events(client, NetworkClientConnected)) == 1
        assert len(client.messages) == 1

    def test_security_message_before_restart(self):
        client, server = self.connect_to_simulated_server()
        message = server.create_message("openDoor")
        assert client.stop() == True

        # new program: it does not know the messages received by the old one
        with mock.patch("classes.networks.networkClient.NETWORK_CLIENT_START_MARGIN", 0):
            newClient = self.create_network_client(server.port)
            assert newClient.start(self.secretKey) == True
            server.accept()
            server.send(message)
            self.wait_event(newClient, MessageTooOld)
        assert (newClient.messages, self.get_events(newClient, NetworkClientConnected)) == ([], [])

    def test_security_damaged_data(self):
        client, server = self.connect_to_simulated_server()
        badDatas = [b"\x00\xff", b"{}", b"null", b"[" * 100000, b'{"a":' * 100000, "é".encode("latin-1")]

        for number, data in enumerate(badDatas):
            assert NetworkTool.send_data(server.connection, data) == True
            self.wait_event(client, FailedReceiveMessage, number + 1)
        assert client.networkClientIsConnected == True

        # size bigger than the limit: the connection is closed before the data, then the client comes back
        server.connection.sendall(b"\xff\xff\xff\xff")
        self.wait_event(client, NetworkClientDisconnected)
        server.accept()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        assert client.wait_connection(10) == True

    def test_security_secret_values(self):
        with tempfile.TemporaryDirectory() as directory:
            server = self.create_server()
            assert server.start(self.secretKey) == True
            client = self.connect_network_client(server, logFilePath=os.path.join(directory, "client.log"))
            assert client.send_message(Message(messageContent={"password": "valeur-secrete"})) == True
            assert server.send_message("kitchen", Message(messageContent={"password": "valeur-secrete"})) == True
            assert self.wait_until(lambda: len(client.messages) == 1) == True
            assert server.stop() == True
            self.wait_event(client, FailedConnectNetworkClient)
            assert client.send_message(Message(messageContent={"password": "valeur-secrete"})) == False

            texts = [str(client), repr(client), client.to_json(), LogFileTool.read_file(client.logFilePath)]
            texts += [event.to_json() for event in client.events] + [str(event) for event in client.events]
            for text in texts:
                assert self.secretKey not in text
                assert "valeur-secrete" not in text

            # the address is only in the saved settings
            for text in texts[:2] + texts[3:]:
                assert "127.0.0.1" not in text
            assert client.stop() == True

    def test_security_addresses_in_a_comparison(self):
        event = NetworkClientDiffChecked(readOnly=False)
        assert event.compare_instances(NetworkClient(networkClientServerAddress="198.51.100.7"), NetworkClient(networkClientServerAddress="raspberry.local")) == True
        assert event.isEqual == False
        assert event.differences["networkClientServerAddress"] == {"old": "hidden", "new": "hidden"}
        assert "198.51.100.7" not in event.to_json()

    def test_security_on_event_without_end(self):
        calls = []
        server = self.create_server()
        assert server.start(self.secretKey) == True
        client = self.create_network_client(server.networkServerListenedPort)

        def send_all_events(event):
            calls.append(event)
            client.send_event(event)

        client.on_event = send_all_events
        assert client.start(self.secretKey) == True

        # started, connected, received: nothing for the messages sent by on_event
        assert self.wait_until(lambda: len(calls) == 3) == True
        time.sleep(0.1)
        assert len(calls) == 3

    def test_security_informations_without_signature(self):
        client, server = self.connect_to_simulated_server()
        message = server.create_message("a\nfalse line", messageSender="garage")
        message.unlock()
        message.sign(Message.create_secret_key())
        server.send(message)
        event = self.wait_event(client, InvalidMessageSignature)
        assert (event.targetMessageSender, event.targetMessageSubject, event.targetClassUuid) == ("", "", "")

    def test_security_log_of_a_server_off(self):
        with tempfile.TemporaryDirectory() as directory:
            client = self.create_network_client(logFilePath=os.path.join(directory, "client.log"))

            with mock.patch.object(NetworkTool, "try_connection", return_value={"connection": None, "state": "refused"}) as tryConnection:
                assert client.start(self.secretKey) == True
                assert self.wait_until(lambda: tryConnection.call_count >= 10) == True
                assert client.stop() == True

            entries = [entry["message"] for entry in LogFileTool.read_log_entries(client.logFilePath)]
            assert entries == ["network client started", "failed connect network client: server not reachable: refused", "network client stopped"]

    def test_security_messages_hidden_on_the_network(self):
        client, server = self.connect_to_simulated_server()
        assert client.send_message(Message(messageSubject="openDoor", messageContent={"doorCode": "1234-secret"})) == True
        travellingData = NetworkTool.receive_data(server.connection)

        for hiddenText in (b"openDoor", b"doorCode", b"1234-secret", b"kitchen", b"homeAutomationSystem", b"Message", self.secretKey.encode()):
            assert hiddenText not in travellingData

        # only the secret key allows to read it
        assert EncryptionTool.decrypt_data(travellingData, Message.create_secret_key()) is None
        assert Message.__init_from_bytes__(EncryptionTool.decrypt_data(travellingData, self.secretKey)).messageContent == {"doorCode": "1234-secret"}

    def test_security_message_not_encrypted(self):
        client, server = self.connect_to_simulated_server()
        NetworkTool.send_data(server.connection, server.create_message("openDoor").to_bytes())
        self.wait_event(client, FailedReceiveMessage)
        assert client.messages == []
