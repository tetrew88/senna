"""extra import"""
import copy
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
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerDiffChecked import NetworkServerDiffChecked
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import NetworkServerClientDisconnected
from tests.commons.testHelpers.testClients import *

class Test_networkServer_s(NetworkServerTests, unittest.TestCase):
    """
        security testing class of the NetworkServer

            test scenarios:
                1. A program without the good key is refused at its first message, and never receives anything
                2. A copied message sent again is refused, also from another connection
                3. A message copied before a restart of the server is refused after it
                4. A client can not speak in the name of another one on its connection
                5. The damaged data never stop the server
                6. The secret key is never in the saved data, the texts, the events or the log
                7. The addresses are never in the events or the log
                8. An on_event which sends messages never calls itself without end
                9. By default, the server is only visible from this computer
                10. The informations of a message without good signature are not written in the event
                11. A message is never readable on the network
                12. A message which is signed but not encrypted is refused
                13. An encrypted message modified on the network is refused
    """

    def setUp(self):
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server()

    def test_security_other_key(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, identify=False)
        client.secretKey = Message.create_secret_key()
        client.send(client.create_message(CLIENT_IDENTIFICATION_SUBJECT))

        assert self.wait_event(self.server, FailedReceiveMessage).subEvent == "data not conform or other secret key"
        assert self.server.send_event_to_all(Event()) == []
        assert client.receive() is None
        assert self.wait_until(lambda: NetworkTool.is_connection_alive(client.connection) == False) == True
        assert (self.server.networkServerClientsNames, self.server.messages) == ([], [])

    def test_security_message_sent_again(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        message = client.create_message("openDoor")
        client.send(message)
        client.send(message)
        self.wait_event(self.server, MessageAlreadyReceived)

        # another program gives the copy as its first message: it does not take the place of the real client
        thief = self.create_client(self.server, identify=False)
        thief.send(message)
        self.wait_event(self.server, MessageAlreadyReceived, 2)
        assert thief.receive() is None
        assert self.server.is_client_connected("kitchen") == True
        assert self.get_events(self.server, NetworkServerClientDisconnected) == []
        assert len(self.server.messages) == 1

    def test_security_message_before_restart(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        message = client.create_message("openDoor")
        assert self.server.stop() == True

        # new program: it does not know the messages received by the old one
        server = self.create_server()
        with mock.patch("classes.networks.networkServer.NETWORK_SERVER_START_MARGIN", 0):
            assert server.start(self.secretKey) == True
            thief = self.create_client(server, identify=False)
            thief.send(message)
            self.wait_event(server, MessageTooOld)
        assert (server.messages, server.networkServerClientsNames) == ([], [])

    def test_security_name_of_another_client(self):
        assert self.server.start(self.secretKey) == True
        self.create_client(self.server, "garage")
        client = self.create_client(self.server)
        client.send(client.create_message("openDoor", messageSender="garage"))
        assert self.wait_event(self.server, MessageRefused).subEvent == "message of another client"
        assert self.server.messages == []
        assert self.server.networkServerClientsNames == ["garage", "kitchen"]

    def test_security_damaged_data(self):
        assert self.server.start(self.secretKey) == True
        badDatas = [b"\x00\xff", b"{}", b"null", b"[" * 100000, b'{"a":' * 100000, "é".encode("latin-1")]

        for number, data in enumerate(badDatas):
            client = self.create_client(self.server, identify=False)
            assert NetworkTool.send_data(client.connection, data) == True
            self.wait_event(self.server, FailedReceiveMessage, number + 1)
            assert client.receive() is None

        # size bigger than the limit: the connection is closed before the data
        client = self.create_client(self.server, identify=False)
        client.connection.sendall(b"\xff\xff\xff\xff")
        assert self.wait_until(lambda: NetworkTool.is_connection_alive(client.connection) == False) == True

        self.create_client(self.server)
        assert self.server.networkServerClientsNames == ["kitchen"]

    def test_security_secret_values(self):
        with tempfile.TemporaryDirectory() as directory:
            self.server.logFilePath = os.path.join(directory, "server.log")
            assert self.server.start(self.secretKey) == True
            client = self.create_client(self.server)
            client.send(client.create_message("test", {"password": "valeur-secrete"}))
            client.send(client.create_message(messageRecipient="garage"))
            self.wait_event(self.server, MessageRefused)
            assert self.server.send_message("nobody", Message(messageContent={"password": "valeur-secrete"})) == False

            texts = [str(self.server), repr(self.server), self.server.to_json(), LogFileTool.read_file(self.server.logFilePath)]
            texts += [event.to_json() for event in self.server.events] + [str(event) for event in self.server.events]
            for text in texts:
                assert self.secretKey not in text
                assert "valeur-secrete" not in text

            for text in texts[:2] + texts[3:]:
                assert "127.0.0.1" not in text
            assert self.server.stop() == True

    def test_security_addresses_in_a_comparison(self):
        event = NetworkServerDiffChecked(readOnly=False)
        assert event.compare_instances(NetworkServer(networkServerAddress="198.51.100.7"), NetworkServer(networkServerAddress="0.0.0.0")) == True
        assert event.isEqual == False
        assert event.differences["networkServerAddress"] == {"old": "hidden", "new": "hidden"}
        assert "198.51.100.7" not in event.to_json()

    def test_security_on_event_without_end(self):
        calls = []

        def send_all_events(event):
            calls.append(event)
            self.server.send_event_to_all(event)
            self.server.send_message("nobody", Message())

        self.server.on_event = send_all_events
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, identify=False)
        client.send(client.create_message())
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True

        # started, connected, received: nothing for the messages sent by on_event
        assert len(calls) == 3

    def test_security_local_by_default(self):
        assert self.server.start(self.secretKey) == True
        listenedAddresses = []

        with mock.patch.object(NetworkTool, "start_listening", side_effect=lambda port, address: listenedAddresses.append(address)):
            assert self.create_server().start(self.secretKey) == False
        assert listenedAddresses == ["127.0.0.1"]

    def test_security_informations_without_signature(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, identify=False)
        message = client.create_message("a\nfalse line", messageSender="garage")
        message.unlock()
        message.sign(Message.create_secret_key())
        client.send(message)
        event = self.wait_event(self.server, InvalidMessageSignature)
        assert (event.targetMessageSender, event.targetMessageSubject, event.targetClassUuid) == ("", "", "")

    def test_security_messages_hidden_on_the_network(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        travellingData = []
        realSending = NetworkTool.send_data

        with mock.patch.object(NetworkTool, "send_data", side_effect=lambda connection, data: travellingData.append(data) or realSending(connection, data)):
            assert self.server.send_message("kitchen", Message(messageSubject="openDoor", messageContent={"doorCode": "1234-secret"})) == True

        assert client.receive().messageContent == {"doorCode": "1234-secret"}
        assert len(travellingData) == 1

        for hiddenText in (b"openDoor", b"doorCode", b"1234-secret", b"kitchen", b"homeAutomationSystem", b"Message", self.secretKey.encode()):
            assert hiddenText not in travellingData[0]

    def test_security_message_not_encrypted(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, identify=False)

        # good key, good signature: the message must be hidden too
        NetworkTool.send_data(client.connection, client.create_message(CLIENT_IDENTIFICATION_SUBJECT).to_bytes())
        self.wait_event(self.server, FailedReceiveMessage)
        assert client.receive() is None
        assert self.server.networkServerClientsNames == []

    def test_security_encrypted_message_modified(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        data = bytearray(client.encrypt(client.create_message("openDoor")))
        data[len(data) // 2] ^= 1
        NetworkTool.send_data(client.connection, bytes(data))
        self.wait_event(self.server, FailedReceiveMessage)
        assert self.server.messages == []
        assert self.server.is_client_connected("kitchen") == True
