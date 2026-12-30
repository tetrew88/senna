"""extra import"""
import os
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import FailedReceiveMessage
from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import FailedSendMessage
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import InvalidMessageSignature
from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import MessageAlreadyReceived
from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import MessageRefused
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import FailedConnectNetworkClient
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedProcessNetworkClientMessage import FailedProcessNetworkClientMessage
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStartNetworkClient import FailedStartNetworkClient
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStopNetworkClient import FailedStopNetworkClient
from classes.events.messageEvents.messageOperationEvents.messageReceived import MessageReceived
from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import NetworkClientConnected
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import NetworkClientDisconnected
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStarted import NetworkClientStarted
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStopped import NetworkClientStopped
from classes.networks import networkClient as networkClientModule
from classes.networks.hosts.sennaHost import SennaHost
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testClients import *
from tests.commons.testHelpers.testDiscoveries import *

class Test_networkClient_u(DiscoveryTests, NetworkClientTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkClient

            heritage:
                DiscoveryTests
                NetworkClientTests
                CommonClassTests_u

            attributes:
                server: real server to which the clients connect, it keeps its messages and its events
                secretKey: key shared by the server and its clients

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                properties
                readOnly properties
                check methods
                start and stop
                start refusals
                failed start
                stop refusals
                failed stop
                stop by on_message and by on_event
                wait
                wait_connection
                basic methods of the mods
                failed connection
                delays between the tries
                refused identification
                identification without answer
                stop during the identification
                message received before the answer
                lost connection
                error during the listening
                received message
                failed on_message
                refused messages
                too old messages
                forgotten messages
                send_message
                failed send_message
                send_event
                failed send_event
                emit_event
                event text and log level
                write_log
                get_log_file
                update
                to_dict and from_dict
                refusal of the mother
                client without address
                server not found
                announcements
                failed announcements
                __str__
    """

    coreClass = NetworkClient

    def setUp(self):
        self.use_short_delays()
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server()
        self.instance = NetworkClient(networkClientName="testClient", networkClientServerName="testServer", networkClientServerAddress="raspberry.local", networkClientServerPort=6060, logFilePath="", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def get_event_types(self, client):
        return [type(event) for event in client.events]

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "NetworkClient"
        assert self.instance.className == "NetworkClient"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.networkClientName, self.instance.networkClientServerName, self.instance.networkClientServerAddress, self.instance.networkClientServerPort) == ("testClient", "testServer", "raspberry.local", 6060)
        assert self.instance.networkClientIsRunning == False
        assert self.instance.networkClientIsConnected == False
        assert self.instance.networkClientRegistry is None

        client = NetworkClient()
        assert client.readOnly == True
        assert (client.networkClientName, client.networkClientServerName, client.networkClientServerAddress, client.networkClientServerPort, client.logFilePath) == ("", "", "127.0.0.1", 25050, "")

    def test_creation_with_bad_values(self):
        for values in ({"networkClientName": 1}, {"networkClientName": "a\nb"}, {"networkClientServerName": " a"}, {"networkClientServerAddress": "a b"}, {"networkClientServerPort": 0}, {"networkClientServerPort": "5050"}, {"logFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                NetworkClient(**values)

    def test_properties(self):
        values = [("networkClientName", "other", 1), ("networkClientServerName", "otherServer", "a\nb"), ("networkClientServerAddress", "::1", "a b"), ("networkClientServerPort", 1, 0), ("logFilePath", "other.log", 1)]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 6
        self.instance.networkClientName = ""
        self.instance.networkClientServerName = ""
        self.instance.lock()

        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        for name in ("networkClientIsRunning", "networkClientIsConnected", "networkClientRegistry"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

    def test_check_methods(self):
        for name, badValue in [("networkClientName", 1), ("networkClientServerName", 1), ("networkClientServerAddress", "a b"), ("networkClientServerPort", 0), ("logFilePath", None)]:
            client = NetworkClient()
            assert getattr(client, f"check_{name}_conformity")() == True
            setattr(client, f"_{name}", badValue)
            assert getattr(client, f"check_{name}_conformity")() == False
            assert client.check_attributes_conformity() == False

        client = NetworkClient()
        client._id = "bad"
        assert client.check_attributes_conformity() == False

    def test_start_and_stop(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        assert client.networkClientIsRunning == True
        assert client.networkClientIsConnected == True
        assert self.server.networkServerClientsNames == ["kitchen"]
        assert isinstance(client.networkClientRegistry, ClassRegistry)

        assert client.stop() == True
        assert client.networkClientIsRunning == False
        assert client.networkClientIsConnected == False
        assert client._secretKey == ""
        assert self.get_event_types(client) == [NetworkClientStarted, NetworkClientConnected, MessageReceived, NetworkClientDisconnected, NetworkClientStopped]
        assert client.events[3].subEvent == ""
        assert (client.events[1].targetNetworkClientIsConnected, client.events[4].targetNetworkClientIsRunning) == (True, False)
        assert self.wait_until(lambda: self.server.networkServerClientsNames == []) == True

        # the client can start again, with the registry of the mods
        registry = ClassRegistry()
        assert client.start(self.secretKey, registry) == True
        assert client.wait_connection(10) == True
        assert client.networkClientRegistry is registry

        # the answer to the identification is not a message for the program
        assert client.messages == []

    def test_start_refusals(self):
        client = self.create_network_client()

        for secretKey, registry, reason in [("short", None, "secret key not conform"), (None, None, "secret key not conform"), (self.secretKey, "bad", "registry not conform")]:
            assert client.start(secretKey, registry) == False
            assert client.events[-1].subEvent == reason

        for name, serverName, reason in [("", "homeAutomationSystem", "client without name"), ("kitchen", "", "server without name"), ("kitchen", "kitchen", "client with the name of the server")]:
            client.networkClientName = name
            client.networkClientServerName = serverName
            assert client.start(self.secretKey) == False
            assert client.events[-1].subEvent == reason

        assert self.get_event_types(client) == [FailedStartNetworkClient] * 6
        client.networkClientServerName = "homeAutomationSystem"

        assert self.server.start(self.secretKey) == True
        client.networkClientServerPort = self.server.networkServerListenedPort
        client.lock()
        assert client.start(self.secretKey) == False
        client.unlock()
        assert client.start(self.secretKey) == True
        assert client.start(self.secretKey) == False
        assert len(self.get_events(client, FailedStartNetworkClient)) == 6

    def test_failed_start(self):
        client = self.create_network_client()

        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("secret")):
            assert client.start(self.secretKey) == False

        assert client.networkClientIsRunning == False
        assert client._secretKey == ""
        assert self.get_event_types(client) == [FailedStartNetworkClient]
        assert client.events[0].subEvent == "RuntimeError"

    def test_stop_refusals(self):
        assert self.create_network_client().stop() == False
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        assert client.stop(timeout=0) == False

        # a locked client continues to work
        client.lock()
        assert client.stop() == False
        assert self.server.send_message("kitchen", Message()) == True
        assert self.wait_until(lambda: len(client.messages) == 1) == True
        assert client.send_message(Message()) == True
        client.unlock()
        assert client.stop() == True

    def test_failed_stop(self):
        messageCanEnd = threading.Event()
        self.addCleanup(messageCanEnd.set)
        messageStarted = threading.Event()

        def long_work(message):
            messageStarted.set()
            messageCanEnd.wait(30)

        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        client.on_message = long_work
        assert self.server.send_message("kitchen", Message()) == True
        assert messageStarted.wait(10) == True

        # the lock of the calls is taken by the long work: the event is only looked after it
        with mock.patch.object(client, "emit_network_client_event") as emitEvent:
            assert client.stop(timeout=0.1) == False
            emitEvent.assert_called_once_with("failedStop")

        assert client.networkClientIsRunning == True
        messageCanEnd.set()
        assert client.wait(timeout=10) == True

        with mock.patch.object(NetworkClient, "networkClientIsRunning", new_callable=mock.PropertyMock, return_value=True):
            assert client.stop(timeout=0.05) == False
        assert type(client.events[-1]) == FailedStopNetworkClient

    def test_stop_by_on_message_and_by_on_event(self):
        results = []
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)

        def stop_client(message):
            # the thread can not wait for its own end
            results.append(client.wait(timeout=30))
            results.append(client.stop())
            results.append(client.wait_connection(timeout=30))

        client.on_message = stop_client
        assert self.server.send_message("kitchen", Message()) == True
        assert client.wait(timeout=10) == True
        assert results == [False, True, False]

        # stopped as soon as it starts
        client.on_event = lambda event: client.stop()
        assert client.start(self.secretKey) == True
        assert client.wait(timeout=10) == True

    def test_wait(self):
        client = self.create_network_client()
        assert client.wait() == True
        client.join_thread(1)
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        assert client.wait(timeout=0.05) == False
        assert client.wait(timeout="bad") == False

        threading.Timer(0.05, client.stop).start()
        assert client.wait() == True

    def test_wait_connection(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.wait_connection() == False

        # the server exists but it does not answer yet
        assert client.start(self.secretKey) == True
        assert client.wait_connection(0.05) == False
        assert client.wait_connection("bad") == False
        server.accept()
        threading.Timer(0.05, server.send, (server.create_message(CLIENT_ACCEPTED_SUBJECT),)).start()
        assert client.wait_connection() == True

    def test_basic_methods_of_the_mods(self):
        client = NetworkClient()
        assert client.on_message(Message()) is None
        assert client.on_event(Event()) is None
        assert client.is_event_logged(NetworkClientStarted()) == True
        assert client.is_event_logged(FailedSendMessage()) == True
        assert client.is_event_logged(MessageSent()) == False
        assert client.is_event_logged(MessageReceived()) == False

    def test_failed_connection(self):
        client = self.create_network_client()
        results = [{"connection": None, "state": state} for state in ("refused", "refused", "refused", "timeout", "refused")]
        tries = []

        def try_connection(address, port):
            tries.append((address, port))

            return results[min(len(tries), len(results)) - 1]

        with mock.patch.object(NetworkTool, "try_connection", side_effect=try_connection):
            assert client.start(self.secretKey) == True
            assert self.wait_until(lambda: len(tries) >= 8) == True
            assert client.networkClientIsConnected == False
            assert client.stop() == True

        # the same failure is only told one time
        assert set(tries) == {("127.0.0.1", NETWORK_SERVER_PORT)}
        assert [event.subEvent for event in self.get_events(client, FailedConnectNetworkClient)] == ["server not reachable: refused", "server not reachable: timeout", "server not reachable: refused"]
        assert self.get_events(client, NetworkClientDisconnected) == []

        # the error of a mod does not end the client
        with mock.patch.object(client, "connect", side_effect=ValueError("secret")):
            assert client.start(self.secretKey) == True
            assert self.wait_until(lambda: client.events[-1].subEvent == "ValueError") == True
            assert client.networkClientIsRunning == True
            assert client.stop() == True

    def test_delays_between_the_tries(self):
        client = self.create_network_client()

        # request which never waits, and which asks the end after 8 tries
        stopRequest = mock.Mock()
        stopRequest.is_set.side_effect = lambda: stopRequest.wait.call_count >= 8

        with mock.patch("classes.networks.networkClient.NETWORK_CLIENT_FIRST_DELAY", 1.0), mock.patch("classes.networks.networkClient.NETWORK_CLIENT_MAX_DELAY", 30.0):
            with mock.patch.object(client, "connect", return_value="server not reachable"):
                client.keep_connection(stopRequest)
            assert [call.args[0] for call in stopRequest.wait.call_args_list] == [1, 2, 4, 8, 16, 30, 30, 30]

            # connections of one second, then a long one: the delay is short again after it
            durations = [1, 1, 1, 40, 1, 1, 1, 1]
            clock = [0.0]
            stopRequest.wait.reset_mock()

            def listen_server(server, request):
                clock[0] = clock[0] + durations[stopRequest.wait.call_count]

            with mock.patch.object(client, "connect", return_value=""), mock.patch.object(client, "listen_server", side_effect=listen_server):
                with mock.patch("classes.networks.networkClient.time.monotonic", side_effect=lambda: clock[0]):
                    client.keep_connection(stopRequest)
            assert [call.args[0] for call in stopRequest.wait.call_args_list] == [1, 2, 4, 1, 2, 4, 8, 16]

    def test_refused_identification(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_network_client(self.server.networkServerListenedPort)
        assert client.start(Message.create_secret_key()) == True
        assert self.wait_event(client, FailedConnectNetworkClient).subEvent == "client refused by the server"
        assert client.networkClientIsConnected == False
        assert client.stop() == True

        # the answer is not made by the server
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT, messageSender="garage"))
        assert self.wait_event(client, FailedConnectNetworkClient).subEvent == "answer of the server refused"
        assert self.get_events(client, NetworkClientConnected) == []

        # the first message can not be sent
        with mock.patch.object(Message, "sign", return_value=False):
            assert client.identify({"connection": server.connection, "clientName": "kitchen", "serverName": "homeAutomationSystem", "isIdentified": False}, threading.Event()) == "message not signed"

    def test_identification_without_answer(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)

        with mock.patch("classes.networks.networkClient.NETWORK_IDENTIFICATION_TIMEOUT", 0.2):
            assert client.start(self.secretKey) == True
            message = server.accept()
            assert (message.messageSender, message.messageRecipient, message.messageSubject) == ("kitchen", "homeAutomationSystem", CLIENT_IDENTIFICATION_SUBJECT)

            # an empty data is not an answer
            assert NetworkTool.send_data(server.connection, b"") == True
            assert self.wait_event(client, FailedConnectNetworkClient).subEvent == "no answer of the server"

    def test_stop_during_the_identification(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "server not connected"

        # the stop does not wait for the answer
        startTime = time.monotonic()
        assert client.stop() == True
        assert time.monotonic() - startTime < 5
        assert self.get_event_types(client) == [NetworkClientStarted, FailedSendMessage, NetworkClientStopped]

    def test_message_received_before_the_answer(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.send(server.create_message("welcome"))
        assert client.wait_connection(10) == True
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        server.send(server.create_message("second"))
        assert self.wait_until(lambda: len(client.messages) == 2) == True
        assert [message.messageSubject for message in client.messages] == ["welcome", "second"]
        assert len(self.get_events(client, NetworkClientConnected)) == 1

    def test_lost_connection(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        NetworkTool.close_connection(self.server.get_client_connection("kitchen")["connection"])

        event = self.wait_event(client, NetworkClientDisconnected)
        assert (event.subEvent, event.targetNetworkClientIsConnected, event.targetNetworkClientIsRunning) == ("connection lost", False, True)
        self.wait_event(client, NetworkClientConnected, 2)
        assert client.wait_connection(10) == True
        assert client.stop() == True
        assert client.end_connection() == False

        # a silent server is not a lost connection
        with mock.patch("classes.networks.networkClient.NETWORK_WAIT_TIMEOUT", 0.02):
            assert client.start(self.secretKey) == True
            assert client.wait_connection(10) == True
            time.sleep(0.1)
            assert client.networkClientIsConnected == True
            assert len(self.get_events(client, NetworkClientDisconnected)) == 2

    def test_error_during_the_listening(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)

        with mock.patch.object(client, "receive_message", side_effect=ValueError("secret")):
            assert self.server.send_message("kitchen", Message()) == True
            assert self.wait_event(client, FailedReceiveMessage).subEvent == "ValueError"
        self.wait_event(client, NetworkClientDisconnected)
        assert client.wait_connection(10) == True

    def test_received_message(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)

        # an empty data only says that the server is still there
        assert NetworkTool.send_data(self.server.get_client_connection("kitchen")["connection"], b"") == True
        assert self.server.send_message("kitchen", Message(messageSubject="setLight", messageContent={"light": "on"})) == True
        assert self.wait_until(lambda: len(client.messages) == 1) == True

        message = client.messages[0]
        assert (message.messageSender, message.messageSubject, message.messageContent, message.readOnly) == ("homeAutomationSystem", "setLight", {"light": "on"}, True)
        assert self.wait_event(client, MessageReceived, 2).targetMessageSubject == "setLight"

    def test_failed_on_message(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        client.on_message = mock.Mock(side_effect=KeyError("secret"))
        assert self.server.send_message("kitchen", Message()) == True
        assert self.wait_event(client, FailedProcessNetworkClientMessage).subEvent == "KeyError"

        # the client stays connected
        assert self.server.send_message("kitchen", Message()) == True
        self.wait_event(client, FailedProcessNetworkClientMessage, 2)
        assert client.networkClientIsConnected == True

    def test_refused_messages(self):
        server = self.create_simulated_server()
        client = self.create_network_client(server.port)
        assert client.start(self.secretKey) == True
        server.accept()
        server.send(server.create_message(CLIENT_ACCEPTED_SUBJECT))
        self.wait_event(client, MessageReceived)

        otherKeyMessage = server.create_message()
        otherKeyMessage.unlock()
        otherKeyMessage.sign(Message.create_secret_key())
        goodMessage = server.create_message()
        otherKey = Message.create_secret_key()

        for data, eventClass, reason in [
            (b"not a message", FailedReceiveMessage, "data not conform or other secret key"),
            (goodMessage.to_bytes(), FailedReceiveMessage, "data not conform or other secret key"),
            (EncryptionTool.encrypt_data(goodMessage.to_bytes(), otherKey), FailedReceiveMessage, "data not conform or other secret key"),
            (EncryptionTool.encrypt_data(b"[]", self.secretKey), FailedReceiveMessage, "data not conform or other secret key"),
            (server.encrypt(otherKeyMessage), InvalidMessageSignature, "homeAutomationSystem"),
            (server.encrypt(server.create_message(messageRecipient="garage")), MessageRefused, "message for another program"),
            (server.encrypt(server.create_message(messageSender="garage")), MessageRefused, "message of another program"),
            (server.encrypt(goodMessage), MessageReceived, ""),
            (server.encrypt(goodMessage), MessageAlreadyReceived, "")
        ]:
            count = len(client.events)
            assert NetworkTool.send_data(server.connection, data) == True
            assert self.wait_until(lambda: len(client.events) > count) == True, reason
            assert (type(client.events[-1]), client.events[-1].subEvent) == (eventClass, reason)

        # a refused message does not close the connection of the server
        assert client.networkClientIsConnected == True
        assert [message.uuid for message in client.messages] == [goodMessage.uuid]

    def test_too_old_messages(self):
        client = self.create_network_client()
        now = datetime.now(timezone.utc)
        client._startTime = time.monotonic() - 1000

        for age, tooOld in [(0, False), (200, False), (-200, False), (400, True), (-400, True)]:
            message = Message(messageDatetime=now - timedelta(seconds=age))
            assert client.is_message_too_old(message) == tooOld, age

        # expired by its own duration of validity
        message = Message(timeToLive=1, readOnly=False)
        message._lastModificationDatetime = now - timedelta(seconds=5)
        assert client.is_message_too_old(message) == True

        # signed before the start of the client
        client._startTime = time.monotonic() - 10
        assert client.is_message_too_old(Message(messageDatetime=now - timedelta(seconds=5))) == False
        assert client.is_message_too_old(Message(messageDatetime=now - timedelta(seconds=30))) == True

        client._secretKey = self.secretKey
        message = Message(messageSender="homeAutomationSystem", messageRecipient="kitchen", readOnly=False)
        message.sign(self.secretKey)
        with mock.patch.object(client, "is_message_too_old", return_value=True):
            assert client.check_message({"clientName": "kitchen", "serverName": "homeAutomationSystem"}, message) == {"operation": "tooOld", "message": message, "subEvent": ""}

    def test_forgotten_messages(self):
        client = self.create_network_client()
        now = datetime.now(timezone.utc)
        client._receivedMessages = {"old": now - timedelta(seconds=MAX_MESSAGE_AGE + 5), "recent": now, "future": now + timedelta(seconds=200)}
        message = Message()
        assert client.remember_message(message) == True
        assert client.remember_message(message) == False
        assert sorted(client._receivedMessages) == sorted(["recent", "future", message.uuid])

    def test_send_message(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        message = Message(messageSender="nobody", messageSubject="temperature", messageContent={"value": 20.5})
        checksum = message.checksum
        assert client.send_message(message) == True
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True

        received = self.server.messages[0]
        assert (received.messageSender, received.messageRecipient, received.messageSubject, received.messageContent) == ("kitchen", "homeAutomationSystem", "temperature", {"value": 20.5})

        # a copy is sent: the message can be used again
        assert message.checksum == checksum
        assert received.uuid != message.uuid
        assert self.wait_event(client, MessageSent).targetMessageRecipient == "homeAutomationSystem"

    def test_failed_send_message(self):
        client = self.create_network_client()
        assert client.send_message("bad") == False
        assert client.events == []
        assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "server not connected"

        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        self.wait_event(client, MessageReceived)
        badMessage = Message()
        badMessage._id = "bad"

        assert client.send_message(badMessage) == False
        assert client.events[-1].subEvent == "message not conform"
        assert client.send_message(Message(messageContent={"text": "a" * MAX_NETWORK_DATA_SIZE})) == False
        assert client.events[-1].subEvent == "message too big"

        with mock.patch.object(Message, "sign", return_value=False):
            assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "message not signed"

        with mock.patch.object(EncryptionTool, "encrypt_data", return_value=b""):
            assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "message not encrypted"

        with mock.patch.object(Message, "to_bytes", side_effect=ValueError("secret")):
            assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "ValueError"
        assert client.send_message(Message(messageSubject="still connected")) == True

        with mock.patch.object(NetworkTool, "send_data", return_value=False):
            assert client.send_message(Message()) == False
        assert client.events[-1].subEvent == "connection lost"
        assert len(self.get_events(client, FailedSendMessage)) == 6

    def test_send_event(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        event = Event(event="door opened", subEvent="garage")
        assert client.send_event(event) == True
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True

        message = self.server.messages[0]
        assert message.messageSubject == NETWORK_EVENT_SUBJECT
        receivedEvent = message.create_content_instance(ClassRegistry(), Event)
        assert (receivedEvent.uuid, receivedEvent.subEvent) == (event.uuid, "garage")

    def test_failed_send_event(self):
        # never started: no registry
        assert self.create_network_client().send_event(Event()) == False

        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server)
        self.wait_event(client, MessageReceived)
        count = len(client.events)
        for badEvent in ("bad", None, Message()):
            assert client.send_event(badEvent) == False
        assert len(client.events) == count

        class UnknownModEvent(Event):
            pass

        assert client.send_event(UnknownModEvent()) == False
        assert client.events[-1].subEvent == "event not conform or not in the registry"
        with mock.patch.object(Message, "set_content_from_instance", side_effect=ValueError("secret")):
            assert client.send_event(Event()) == False
        assert len(self.get_events(client, FailedSendMessage)) == 2

    def test_emit_event(self):
        client = self.create_network_client()
        event = Event(event="test event")

        with mock.patch.object(client, "write_log") as writeLog:
            assert client.emit_event(event) == True
            assert client.events == [event]
            writeLog.assert_called_once_with("test event", "INFO")

            # the error of a mod is only written in the log
            with mock.patch.object(client, "on_event", side_effect=KeyError("secret")):
                assert client.emit_event(event) == False
            writeLog.assert_called_with("on_event failed: KeyError", "ERROR")

            writeLog.reset_mock()
            assert client.emit_event(MessageSent()) == True
            writeLog.assert_not_called()

            # an event created by on_event is only written in the log
            results = []
            otherEvent = Event(event="other event")
            with mock.patch.object(client, "on_event", side_effect=lambda event: results.append(client.emit_event(otherEvent))) as onEvent:
                assert client.emit_event(event) == True
                onEvent.assert_called_once_with(event)
            assert results == [False]
            writeLog.assert_called_with("other event", "INFO")

    def test_event_text_and_log_level(self):
        assert self.instance.get_event_text(Event(event="test event")) == "test event"
        assert self.instance.get_event_text(NetworkClientDisconnected(subEvent="connection lost")) == "network client disconnected: connection lost"
        assert self.instance.get_event_log_level(Event()) == "INFO"
        assert self.instance.get_event_log_level(Error()) == "ERROR"

    def test_write_log(self):
        client = self.create_network_client()
        assert client.write_log("without log") == False

        with tempfile.TemporaryDirectory() as directory:
            # the folder does not exist
            logPath = os.path.join(directory, "logs", "senna", "client.log")
            client.logFilePath = logPath
            assert client.write_log("first") == True
            client.networkClientName = ""
            assert client.write_log("second", "ERROR") == True

            entries = LogFileTool.read_log_entries(logPath)
            assert [(entry["message"], entry["level"], entry["sourceName"]) for entry in entries] == [("first", "INFO", "kitchen"), ("second", "ERROR", "NetworkClient")]

            # log too big: it becomes an archive
            with mock.patch("classes.networks.networkClient.MAX_LOG_SIZE", 1):
                assert client.write_log("third") == True
            assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath)] == ["third"]
            assert len(LogFileTool.get_log_archives(logPath)) == 1

            # a folder can not be a log
            client.logFilePath = directory
            assert client.write_log("refused") == False

    def test_get_log_file(self):
        client = self.create_network_client()
        assert client.get_log_file() is None

        with tempfile.TemporaryDirectory() as directory:
            client.logFilePath = os.path.join(directory, "client.log")
            client.write_log("first")
            logFile = client.get_log_file()
            assert isinstance(logFile, LogFile)
            assert logFile.logEntryCount == 1

    def test_client_without_address(self):
        self.isolate_discovery()
        client = self.create_network_client(networkClientServerAddress="")
        assert client.isConform == True
        client.networkClientServerAddress = "127.0.0.1"
        client.networkClientServerAddress = ""
        assert client.networkClientServerAddress == ""
        assert NetworkClient.__init_from_dict__(client.to_dict()).networkClientServerAddress == ""

        # refused: another program, and a client which has the name of the server
        client._secretKey = self.secretKey
        hosts = [None, SennaHost(hostName="other", sennaHostRole="server"), SennaHost(hostName="homeAutomationSystem", sennaHostRole="client"), SennaHost(hostName="homeAutomationSystem", sennaHostRole="server")]

        with mock.patch.object(NetworkDiscoveryTool, "receive_announcement", side_effect=hosts):
            assert client.find_server(threading.Event()) is hosts[3]

    def test_server_not_found(self):
        self.isolate_discovery()
        self.replace(networkClientModule, "NETWORK_DISCOVERY_DURATION", 0.05)
        client = self.create_network_client(networkClientServerAddress="")
        assert client.start(self.secretKey) == True
        event = self.wait_event(client, FailedConnectNetworkClient)
        assert event.subEvent == "server not found on the network"
        assert client.stop() == True

        # stop already asked, then port of the announcements not opened
        stopRequest = threading.Event()
        stopRequest.set()
        assert client.find_server(stopRequest) is None
        self.replace(NetworkDiscoveryTool, "start_listening_announcements", lambda: None)
        assert client.find_server(threading.Event()) is None

    def test_announcements(self):
        self.isolate_discovery()
        self.replace(networkClientModule, "NETWORK_DISCOVERY_DURATION", 0.05)
        assert self.create_network_client().is_announced() == False
        client = self.create_network_client(networkClientServerAddress="")
        assert client.is_announced() == True
        assert client.start(self.secretKey) == True

        host = NetworkDiscoveryTool.find_senna_host("kitchen", self.secretKey, 10)
        assert (host.sennaHostRole, host.hostPort) == ("client", -1)

    def test_failed_announcements(self):
        with tempfile.TemporaryDirectory() as directory:
            client = self.create_network_client(logFilePath=os.path.join(directory, "client.log"))
            client.is_announced = mock.Mock(side_effect=ValueError("secret text"))
            assert client.start_announcements(threading.Event()) == False

            with open(client.logFilePath, "r", encoding="utf-8") as file:
                text = file.read()
            assert "network client not announced: ValueError" in text
            assert "secret text" not in text

    def test_update(self):
        values = {"networkClientName": "updated", "networkClientServerName": "updatedServer", "networkClientServerAddress": "::1", "networkClientServerPort": 7070, "logFilePath": "updated.log", "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.instance, name) == values[name], name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"networkClientServerPort": -1})

        self.instance.lock()
        assert self.instance.update({"networkClientName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["networkClientName"], data["networkClientServerName"], data["networkClientServerAddress"], data["networkClientServerPort"], data["logFilePath"]) == ("testClient", "testServer", "raspberry.local", 6060, "")
        assert "networkClientIsRunning" not in data

        client = NetworkClient(readOnly=False)
        assert client.from_dict(data) == True
        assert (client.networkClientName, client.networkClientServerPort) == ("testClient", 6060)

        for badData in (data | {"networkClientServerPort": "bad", "networkClientName": "refused"}, {"networkClientName": "refused"}, "bad"):
            assert client.from_dict(badData) == False
            assert client.networkClientName == "testClient"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        client._networkClientName = 1
        assert client.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("networkClientName: testClient", "networkClientServerName: testServer", "networkClientServerPort: 6060", "logFilePath: ", "networkClientIsRunning: False", "networkClientIsConnected: False"):
            assert line in text
        assert "raspberry.local" not in text

        self.instance._networkClientName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
