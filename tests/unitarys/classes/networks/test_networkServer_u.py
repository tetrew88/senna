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
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedAcceptNetworkServerClient import FailedAcceptNetworkServerClient
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedProcessNetworkServerMessage import FailedProcessNetworkServerMessage
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStartNetworkServer import FailedStartNetworkServer
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStopNetworkServer import FailedStopNetworkServer
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerClientRefused import NetworkServerClientRefused
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCreateServerClient import FailedCreateServerClient
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClient import FailedUpdateServerClient
from classes.events.messageEvents.messageOperationEvents.messageReceived import MessageReceived
from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import NetworkServerClientConnected
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import NetworkServerClientDisconnected
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import NetworkServerStarted
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStopped import NetworkServerStopped
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testClients import *
from tests.commons.testHelpers.testDiscoveries import *

class Test_networkServer_u(DiscoveryTests, NetworkServerTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkServer

            heritage:
                DiscoveryTests
                NetworkServerTests
                CommonClassTests_u

            attributes:
                server: class to test, it keeps its messages and its events
                secretKey: key shared by the server and its clients

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static check methods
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
                basic methods of the mods
                identification of a client
                known clients
                forgotten client
                client created by a mod
                failed creation of a client
                failed update of a client
                connection replaced before its registration
                replaced client
                end of a client
                too many clients
                client without identification
                failed accept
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
                sending to all the clients
                emit_event
                event text and log level
                write_log
                get_log_file
                update
                to_dict and from_dict
                refusal of the mother
                announcements
                failed announcements
                __str__
    """

    coreClass = NetworkServer

    def setUp(self):
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server()
        self.instance = NetworkServer(networkServerName="testServer", networkServerAddress="0.0.0.0", networkServerPort=6060, networkServerMaxClients=5, logFilePath="", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def get_event_types(self):
        return [type(event) for event in self.server.events]

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "NetworkServer"
        assert self.instance.className == "NetworkServer"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.networkServerName, self.instance.networkServerAddress, self.instance.networkServerPort, self.instance.networkServerMaxClients) == ("testServer", "0.0.0.0", 6060, 5)
        assert self.instance.networkServerIsRunning == False
        assert self.instance.networkServerListenedPort == UNKNOWN_NETWORK_PORT
        assert self.instance.networkServerClientsNames == []
        assert self.instance.networkServerClientsCount == 0
        assert self.instance.networkServerRegistry is None

        server = NetworkServer()
        assert server.readOnly == True
        assert (server.networkServerName, server.networkServerAddress, server.networkServerPort, server.networkServerMaxClients, server.logFilePath) == ("", "127.0.0.1", 25050, 32, "")

    def test_creation_with_bad_values(self):
        for values in ({"networkServerName": 1}, {"networkServerName": "a\nb"}, {"networkServerAddress": "localhost"}, {"networkServerPort": 65536}, {"networkServerPort": "5050"}, {"networkServerMaxClients": 0}, {"logFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                NetworkServer(**values)

    def test_static_check_methods(self):
        for name in ("a", "home server", "cuisine-été", "a" * 100):
            assert NetworkServer.check_name_conformity(name) == True, name
        for name in ("", " ", " a", "a ", "a\n", "a" * 101, 1, None):
            assert NetworkServer.check_name_conformity(name) == False, name

        for port in (0, 1, 65535):
            assert NetworkServer.check_listened_port_conformity(port) == True, port
        for port in (-1, 65536, True, False, "0", 1.0, None):
            assert NetworkServer.check_listened_port_conformity(port) == False, port

        for maxClients in (1, 1000):
            assert NetworkServer.check_max_clients_conformity(maxClients) == True, maxClients
        for maxClients in (0, -1, True, 1.0, "1", None):
            assert NetworkServer.check_max_clients_conformity(maxClients) == False, maxClients

    def test_properties(self):
        values = [("networkServerName", "other", 1), ("networkServerAddress", "::1", "localhost"), ("networkServerPort", 0, -1), ("networkServerMaxClients", 1, 0), ("logFilePath", "other.log", 1)]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 6
        self.instance.networkServerName = ""
        self.instance.lock()

        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        for name in ("networkServerIsRunning", "networkServerListenedPort", "networkServerClientsNames", "networkServerClientsCount", "networkServerRegistry"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

    def test_check_methods(self):
        for name, badValue in [("networkServerName", 1), ("networkServerAddress", "bad"), ("networkServerPort", -1), ("networkServerMaxClients", 0), ("logFilePath", None)]:
            server = NetworkServer()
            assert getattr(server, f"check_{name}_conformity")() == True
            setattr(server, f"_{name}", badValue)
            assert getattr(server, f"check_{name}_conformity")() == False
            assert server.check_attributes_conformity() == False

        server = NetworkServer()
        server._id = "bad"
        assert server.check_attributes_conformity() == False

    def test_start_and_stop(self):
        assert self.server.start(self.secretKey) == True
        assert self.server.networkServerIsRunning == True
        assert NetworkTool.is_port_open("127.0.0.1", self.server.networkServerListenedPort) == True
        assert isinstance(self.server.networkServerRegistry, ClassRegistry)
        port = self.server.networkServerListenedPort

        assert self.server.stop() == True
        assert self.server.networkServerIsRunning == False
        assert self.server.networkServerListenedPort == UNKNOWN_NETWORK_PORT
        assert self.server._secretKey == ""
        assert NetworkTool.is_port_open("127.0.0.1", port, 1) == False
        assert self.get_event_types() == [NetworkServerStarted, NetworkServerStopped]
        assert [event.targetNetworkServerIsRunning for event in self.server.events] == [True, False]

        # the server can start again, on the same port, with the registry of the mods
        registry = ClassRegistry()
        self.server.networkServerPort = port
        assert self.server.start(self.secretKey, registry) == True
        assert self.server.networkServerListenedPort == port
        assert self.server.networkServerRegistry is registry

    def test_start_refusals(self):
        for secretKey, registry, reason in [("short", None, "secret key not conform"), (None, None, "secret key not conform"), (self.secretKey, "bad", "registry not conform")]:
            assert self.server.start(secretKey, registry) == False
            assert self.server.events[-1].subEvent == reason

        self.server.networkServerName = ""
        assert self.server.start(self.secretKey) == False
        assert self.server.events[-1].subEvent == "server without name"
        self.server.networkServerName = "homeAutomationSystem"

        # the port is already used by another server
        otherServer = self.create_server()
        assert otherServer.start(self.secretKey) == True
        self.server.networkServerPort = otherServer.networkServerListenedPort
        assert self.server.start(self.secretKey) == False
        assert self.server.events[-1].subEvent == "port not opened"
        assert self.get_event_types() == [FailedStartNetworkServer] * 5
        self.server.networkServerPort = 0

        self.server.lock()
        assert self.server.start(self.secretKey) == False
        self.server.unlock()
        assert self.server.start(self.secretKey) == True
        assert self.server.start(self.secretKey) == False
        assert len(self.server.events) == 6

    def test_failed_start(self):
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("secret")):
            assert self.server.start(self.secretKey) == False

        assert self.server.networkServerIsRunning == False
        assert self.server._secretKey == ""
        assert self.get_event_types() == [FailedStartNetworkServer]
        assert self.server.events[0].subEvent == "RuntimeError"

    def test_stop_refusals(self):
        assert self.server.stop() == False
        assert self.server.start(self.secretKey) == True
        assert self.server.stop(timeout=0) == False

        # a locked server continues to work
        self.server.lock()
        assert self.server.stop() == False
        client = self.create_client(self.server)
        client.send(client.create_message())
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True
        self.server.unlock()
        assert self.server.stop() == True

    def test_failed_stop(self):
        messageCanEnd = threading.Event()
        self.addCleanup(messageCanEnd.set)
        messageStarted = threading.Event()

        def long_work(message):
            messageStarted.set()
            messageCanEnd.wait(30)

        self.server.on_message = long_work
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.send(client.create_message())
        assert messageStarted.wait(10) == True

        # the lock of the calls is taken by the long work: the event is only looked after it
        with mock.patch.object(self.server, "emit_network_server_event") as emitEvent:
            assert self.server.stop(timeout=0.1) == False
            emitEvent.assert_called_once_with("failedStop")

        assert self.server.networkServerIsRunning == True
        messageCanEnd.set()
        assert self.server.wait(timeout=10) == True

        with mock.patch.object(NetworkServer, "networkServerIsRunning", new_callable=mock.PropertyMock, return_value=True):
            assert self.server.stop(timeout=0.05) == False
        assert type(self.server.events[-1]) == FailedStopNetworkServer

    def test_stop_by_on_message_and_by_on_event(self):
        results = []

        def stop_server(message):
            # the thread can not wait for its own end
            results.append(self.server.wait(timeout=30))
            results.append(self.server.stop())

        self.server.on_message = stop_server
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.send(client.create_message())
        assert self.server.wait(timeout=10) == True
        assert results == [False, True]

        # stopped as soon as it starts
        self.server.on_event = lambda event: self.server.stop()
        assert self.server.start(self.secretKey) == True
        assert self.server.wait(timeout=10) == True

    def test_wait(self):
        assert self.server.wait() == True
        self.server.join_threads(1)
        assert self.server.start(self.secretKey) == True
        assert self.server.wait(timeout=0.05) == False
        assert self.server.wait(timeout="bad") == False

        threading.Timer(0.05, self.server.stop).start()
        assert self.server.wait() == True

    def test_basic_methods_of_the_mods(self):
        assert NetworkServer().on_message(Message()) is None
        assert NetworkServer().on_event(Event()) is None
        assert self.server.is_event_logged(NetworkServerStarted()) == True
        assert self.server.is_event_logged(FailedSendMessage()) == True
        assert self.server.is_event_logged(MessageSent()) == False
        assert self.server.is_event_logged(MessageReceived()) == False

    def test_identification_of_a_client(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, "kitchen")
        self.create_client(self.server, "garage")

        assert self.server.networkServerClientsNames == ["garage", "kitchen"]
        assert self.server.networkServerClientsCount == 2
        assert self.server.is_client_connected("kitchen") == True
        assert self.server.is_client_connected("bedroom") == False
        assert self.server.is_client_connected("") == False
        assert self.server.get_client_connection("") is None

        # the identification is not a message for the program
        assert self.server.messages == []
        assert [event.networkServerClientName for event in self.get_events(self.server, NetworkServerClientConnected)] == ["kitchen", "garage"]

        # another first message gives the name too, without answer
        otherClient = self.create_client(self.server, "bedroom", identify=False)
        otherClient.send(otherClient.create_message("getTemperature"))
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True
        assert self.server.is_client_connected("bedroom") == True
        assert otherClient.receive(0.05) is None

        # an empty data only says that the client is still there
        assert NetworkTool.send_data(client.connection, b"") == True
        client.send(client.create_message())
        assert self.wait_until(lambda: len(self.server.messages) == 2) == True

    def test_known_clients(self):
        assert self.server.get_clients() == []
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server, "kitchen")
        self.create_client(self.server, "garage")

        assert [knownClient.serverClientName for knownClient in self.server.get_clients()] == ["garage", "kitchen"]
        for clientName in ("bedroom", "", 1, None, []):
            assert self.server.get_client(clientName) is None, clientName

        knownClient = self.server.get_client("kitchen")
        assert (knownClient.serverClientAddress, knownClient.serverClientIsConnected) == ("127.0.0.1", True)

        client.close()
        self.wait_event(self.server, NetworkServerClientDisconnected)
        assert knownClient.serverClientIsConnected == False
        assert self.server.networkServerClientsNames == ["garage"]
        assert len(self.server.get_clients()) == 2

        # the stop disconnects the others, they stay known
        assert self.server.stop() == True
        assert self.server.get_client("garage").serverClientIsConnected == False
        assert "kitchen" not in self.server.to_json()

    def test_forgotten_client(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        assert self.server.forget_client("kitchen") == False
        assert self.server.forget_client("bedroom") == False
        assert self.server.forget_client(None) == False

        client.close()
        self.wait_event(self.server, NetworkServerClientDisconnected)
        self.server.lock()
        assert self.server.forget_client("kitchen") == False
        self.server.unlock()
        assert self.server.forget_client("kitchen") == True
        assert self.server.get_clients() == []
        assert self.server.update_client("kitchen", "disconnected") == False

        # it is not a ban
        self.create_client(self.server)
        assert self.server.get_client("kitchen").serverClientIsConnected == True

    def test_client_created_by_a_mod(self):
        class ModClient(ServerClient):
            pass

        with mock.patch.object(self.server, "create_client", side_effect=lambda clientName: ModClient(serverClientName=clientName, readOnly=False)):
            assert self.server.start(self.secretKey) == True
            self.create_client(self.server)

        assert type(self.server.get_client("kitchen")) is ModClient
        assert self.server.get_client("kitchen").serverClientIsConnected == True

    def test_failed_creation_of_a_client(self):
        assert self.server.start(self.secretKey) == True

        for clientName, answer, subEvent in (("kitchen", {"side_effect": ValueError("secret")}, "ValueError"), ("garage", {"return_value": None}, "client created not conform"), ("bedroom", {"return_value": ServerClient(serverClientName="other")}, "client created not conform")):
            with mock.patch.object(self.server, "create_client", **answer):
                self.create_client(self.server, clientName)

            event = self.wait_event(self.server, FailedCreateServerClient)
            assert (event.targetServerClientName, event.subEvent) == (clientName, subEvent)
            assert self.server.get_event_text(event) == f"failed create server client: {clientName}: {subEvent}"
            assert type(self.server.get_client(clientName)) is ServerClient
            assert self.server.get_client(clientName).serverClientIsConnected == True

    def test_failed_update_of_a_client(self):
        assert self.server.start(self.secretKey) == True

        with mock.patch.object(ServerClient, "set_message_received", side_effect=ValueError("secret")):
            with mock.patch.object(ServerClient, "set_disconnected", side_effect=KeyError("secret")):
                client = self.create_client(self.server)
                client.send(client.create_message())
                assert self.wait_until(lambda: len(self.server.messages) == 1) == True
                client.close()
                self.wait_event(self.server, NetworkServerClientDisconnected)

        events = self.get_events(self.server, FailedUpdateServerClient)
        assert [event.subEvent for event in events] == ["ValueError", "ValueError", "KeyError"]
        assert [event.targetServerClientIsConnected for event in events] == [True, True, False]

    def test_connection_replaced_before_its_registration(self):
        assert self.server.start(self.secretKey) == True
        self.create_client(self.server)
        connectionDatetime = self.server.get_client("kitchen").serverClientLastConnectionDatetime

        # the old connection does not write on the informations of the new one
        assert self.server.register_client({"name": "kitchen", "connection": None}) == False
        assert self.server.update_client("kitchen", "disconnected") == False
        assert self.server.get_client("kitchen").serverClientLastConnectionDatetime == connectionDatetime
        assert self.server.get_client("kitchen").serverClientIsConnected == True

    def test_replaced_client(self):
        assert self.server.start(self.secretKey) == True
        oldClient = self.create_client(self.server)
        oldConnection = self.server.get_client_connection("kitchen")
        newClient = self.create_client(self.server)

        assert self.server.networkServerClientsNames == ["kitchen"]
        assert self.wait_until(lambda: NetworkTool.is_connection_alive(oldClient.connection) == False) == True
        assert self.server.send_message("kitchen", Message(messageSubject="hello")) == True
        assert newClient.receive().messageSubject == "hello"

        # the old connection is forgotten: its last messages are not accepted, and its end is only told one time
        assert self.server.receive_message(oldConnection, oldClient.encrypt(oldClient.create_message())) == False
        assert self.server.messages == []
        assert self.server.end_client(oldConnection) == False
        connections = [type(event) for event in self.server.events if type(event) in (NetworkServerClientConnected, NetworkServerClientDisconnected)]
        assert connections == [NetworkServerClientConnected, NetworkServerClientDisconnected, NetworkServerClientConnected]

    def test_end_of_a_client(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.close()
        event = self.wait_event(self.server, NetworkServerClientDisconnected)
        assert (event.networkServerClientName, event.targetNetworkServerClientsCount) == ("kitchen", 0)

        # a program which leaves without name creates no event
        unknownClient = self.create_client(self.server, identify=False)
        assert self.wait_until(lambda: len(self.server._clients) == 1) == True
        unknownClient.close()
        assert self.wait_until(lambda: len(self.server._clients) == 0) == True
        assert len(self.get_events(self.server, NetworkServerClientDisconnected)) == 1

        # the stop closes the connections
        client = self.create_client(self.server)
        assert self.server.stop() == True
        assert self.wait_until(lambda: NetworkTool.is_connection_alive(client.connection) == False) == True
        assert self.get_event_types()[-2:] == [NetworkServerClientDisconnected, NetworkServerStopped]

    def test_too_many_clients(self):
        self.server.networkServerMaxClients = 1
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        refusedClient = self.create_client(self.server, "garage", identify=False)
        assert self.wait_event(self.server, NetworkServerClientRefused).subEvent == "too many clients"
        assert refusedClient.receive() is None
        assert self.server.networkServerClientsNames == ["kitchen"]

        # the place of a client which leaves is free
        client.close()
        self.wait_event(self.server, NetworkServerClientDisconnected)
        self.create_client(self.server, "garage")

    def test_client_without_identification(self):
        with mock.patch("classes.networks.networkServer.NETWORK_IDENTIFICATION_TIMEOUT", 0.1):
            assert self.server.start(self.secretKey) == True
            client = self.create_client(self.server, identify=False)
            assert self.wait_event(self.server, NetworkServerClientRefused).subEvent == "no identification"
            assert client.receive() is None

    def test_failed_accept(self):
        assert self.server.start(self.secretKey) == True
        realStart = threading.Thread.start

        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("secret")):
            self.create_client(self.server, identify=False)
            assert self.wait_event(self.server, FailedAcceptNetworkServerClient).subEvent == "RuntimeError"
        assert threading.Thread.start is realStart
        assert self.server._clients == []

        # the server still works after the error of a mod
        with mock.patch.object(self.server, "accept_client", side_effect=ValueError("secret")):
            self.create_client(self.server, identify=False)
            assert self.wait_event(self.server, FailedAcceptNetworkServerClient, 2).subEvent == "ValueError"
        self.create_client(self.server)

    def test_error_during_the_listening(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)

        with mock.patch.object(self.server, "receive_message", side_effect=ValueError("secret")):
            client.send(client.create_message())
            assert self.wait_event(self.server, FailedReceiveMessage).subEvent == "ValueError"
        self.wait_event(self.server, NetworkServerClientDisconnected)

    def test_received_message(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        message = client.create_message("setLight", {"light": "on"})
        client.send(message)
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True

        assert self.server.messages[0].uuid == message.uuid
        assert self.server.messages[0].messageContent == {"light": "on"}
        assert self.server.messages[0].readOnly == True
        event = self.wait_event(self.server, MessageReceived, 2)
        assert (event.targetMessageSender, event.targetMessageSubject) == ("kitchen", "setLight")

    def test_failed_on_message(self):
        self.server.on_message = mock.Mock(side_effect=KeyError("secret"))
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.send(client.create_message())
        event = self.wait_event(self.server, FailedProcessNetworkServerMessage)
        assert (event.networkServerClientName, event.subEvent) == ("kitchen", "KeyError")

        # the client stays connected
        client.send(client.create_message())
        self.wait_event(self.server, FailedProcessNetworkServerMessage, 2)
        assert self.server.is_client_connected("kitchen") == True

    def test_refused_messages(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)

        # the event of the answer can come just after the answer itself
        self.wait_event(self.server, MessageSent)
        otherKeyMessage = client.create_message()
        otherKeyMessage.unlock()
        otherKeyMessage.sign(Message.create_secret_key())
        goodMessage = client.create_message()
        otherKey = Message.create_secret_key()

        for data, eventClass, reason in [
            (b"not a message", FailedReceiveMessage, "data not conform or other secret key"),
            (goodMessage.to_bytes(), FailedReceiveMessage, "data not conform or other secret key"),
            (EncryptionTool.encrypt_data(goodMessage.to_bytes(), otherKey), FailedReceiveMessage, "data not conform or other secret key"),
            (EncryptionTool.encrypt_data(b"[]", self.secretKey), FailedReceiveMessage, "data not conform or other secret key"),
            (client.encrypt(otherKeyMessage), InvalidMessageSignature, "kitchen"),
            (client.encrypt(client.create_message(messageRecipient="garage")), MessageRefused, "message for another program"),
            (client.encrypt(client.create_message(messageSender="garage")), MessageRefused, "message of another client"),
            (client.encrypt(client.create_message(messageSender="a\nb")), MessageRefused, "name of the sender not conform"),
            (client.encrypt(client.create_message(messageSender="homeAutomationSystem")), MessageRefused, "name of the sender not conform"),
            (client.encrypt(goodMessage), MessageReceived, ""),
            (client.encrypt(goodMessage), MessageAlreadyReceived, "")
        ]:
            count = len(self.server.events)
            assert NetworkTool.send_data(client.connection, data) == True
            assert self.wait_until(lambda: len(self.server.events) > count) == True, reason
            assert (type(self.server.events[-1]), self.server.events[-1].subEvent) == (eventClass, reason)

        # a refused message does not close the connection of a known client
        assert self.server.is_client_connected("kitchen") == True
        assert [message.uuid for message in self.server.messages] == [goodMessage.uuid]

    def test_too_old_messages(self):
        client = mock.Mock(name="kitchen")
        now = datetime.now(timezone.utc)
        self.server._startTime = time.monotonic() - 1000

        for age, tooOld in [(0, False), (200, False), (-200, False), (400, True), (-400, True)]:
            message = Message(messageDatetime=now - timedelta(seconds=age))
            assert self.server.is_message_too_old(message) == tooOld, age

        # expired by its own duration of validity
        message = Message(timeToLive=1, readOnly=False)
        message._lastModificationDatetime = now - timedelta(seconds=5)
        assert self.server.is_message_too_old(message) == True

        # signed before the start of the server
        self.server._startTime = time.monotonic() - 10
        assert self.server.is_message_too_old(Message(messageDatetime=now - timedelta(seconds=5))) == False
        assert self.server.is_message_too_old(Message(messageDatetime=now - timedelta(seconds=30))) == True

        self.server._secretKey = self.secretKey
        message = Message(messageSender="kitchen", messageRecipient="homeAutomationSystem", readOnly=False)
        message.sign(self.secretKey)
        with mock.patch.object(self.server, "is_message_too_old", return_value=True):
            assert self.server.check_message({"name": "kitchen"}, message) == {"operation": "tooOld", "message": message, "subEvent": ""}

    def test_forgotten_messages(self):
        now = datetime.now(timezone.utc)
        self.server._receivedMessages = {"old": now - timedelta(seconds=MAX_MESSAGE_AGE + 5), "recent": now, "future": now + timedelta(seconds=200)}
        message = Message()
        assert self.server.remember_message(message) == True
        assert self.server.remember_message(message) == False
        assert sorted(self.server._receivedMessages) == sorted(["recent", "future", message.uuid])

    def test_send_message(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        message = Message(messageSender="nobody", messageSubject="setLight", messageContent={"light": "on"})
        checksum = message.checksum
        assert self.server.send_message("kitchen", message) == True

        received = client.receive()
        assert received.check_signature(self.secretKey) == True
        assert (received.messageSender, received.messageRecipient, received.messageSubject, received.messageContent) == ("homeAutomationSystem", "kitchen", "setLight", {"light": "on"})

        # a copy is sent: the message can be used again
        assert message.checksum == checksum
        assert received.uuid != message.uuid
        assert self.wait_event(self.server, MessageSent, 2).targetMessageRecipient == "kitchen"

    def test_failed_send_message(self):
        assert self.server.send_message("kitchen", "bad") == False
        assert self.server.send_message(1, Message()) == False
        assert self.server.events == []
        assert self.server.send_message("kitchen", Message()) == False
        assert self.server.events[-1].subEvent == "client not connected"

        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        badMessage = Message()
        badMessage._id = "bad"

        assert self.server.send_message("kitchen", badMessage) == False
        assert self.server.events[-1].subEvent == "message not conform"
        assert self.server.send_message("kitchen", Message(messageContent={"text": "a" * MAX_NETWORK_DATA_SIZE})) == False
        assert self.server.events[-1].subEvent == "message too big"

        with mock.patch.object(Message, "sign", return_value=False):
            assert self.server.send_message("kitchen", Message()) == False
        assert self.server.events[-1].subEvent == "message not signed"

        with mock.patch.object(EncryptionTool, "encrypt_data", return_value=b""):
            assert self.server.send_message("kitchen", Message()) == False
        assert self.server.events[-1].subEvent == "message not encrypted"

        with mock.patch.object(Message, "to_bytes", side_effect=ValueError("secret")):
            assert self.server.send_message("kitchen", Message()) == False
        assert self.server.events[-1].subEvent == "ValueError"
        assert self.server.send_message("kitchen", Message(messageSubject="still connected")) == True
        assert client.receive().messageSubject == "still connected"

        with mock.patch.object(NetworkTool, "send_data", return_value=False):
            assert self.server.send_message("kitchen", Message()) == False
        assert self.server.events[-1].subEvent == "connection lost"
        assert len(self.get_events(self.server, FailedSendMessage)) == 7

    def test_send_event(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        event = Event(event="routine", subEvent="good night")
        assert self.server.send_event("kitchen", event) == True

        message = client.receive()
        assert message.messageSubject == NETWORK_EVENT_SUBJECT
        receivedEvent = message.create_content_instance(ClassRegistry(), Event)
        assert (receivedEvent.uuid, receivedEvent.subEvent) == (event.uuid, "good night")

    def test_failed_send_event(self):
        # never started: no registry
        assert self.server.send_event("kitchen", Event()) == False
        assert self.server.send_event_to_all(Event()) == []

        assert self.server.start(self.secretKey) == True
        self.create_client(self.server)
        count = len(self.server.events)
        for badEvent in ("bad", None, Message()):
            assert self.server.send_event("kitchen", badEvent) == False
        assert len(self.server.events) == count

        class UnknownModEvent(Event):
            pass

        assert self.server.send_event("kitchen", UnknownModEvent()) == False
        assert self.server.events[-1].subEvent == "event not conform or not in the registry"
        with mock.patch.object(Message, "set_content_from_instance", side_effect=ValueError("secret")):
            assert self.server.send_event_to_all(Event()) == []
        assert len(self.get_events(self.server, FailedSendMessage)) == 2

    def test_sending_to_all_the_clients(self):
        assert self.server.start(self.secretKey) == True
        clients = [self.create_client(self.server, name) for name in ("kitchen", "garage")]

        assert self.server.send_message_to_all(Message(messageSubject="hello")) == ["garage", "kitchen"]
        assert self.server.send_event_to_all(Event(event="routine")) == ["garage", "kitchen"]
        for client in clients:
            messages = [client.receive(), client.receive()]
            assert [message.messageRecipient for message in messages] == [client.name] * 2
            assert [message.messageSubject for message in messages] == ["hello", "event"]

        realSendData = NetworkTool.send_data
        lostConnection = self.server.get_client_connection("garage")["connection"]
        with mock.patch.object(NetworkTool, "send_data", side_effect=lambda connection, data: connection is not lostConnection and realSendData(connection, data)):
            assert self.server.send_message_to_all(Message()) == ["kitchen"]

    def test_emit_event(self):
        event = Event(event="test event")

        with mock.patch.object(self.server, "write_log") as writeLog:
            assert self.server.emit_event(event) == True
            assert self.server.events == [event]
            writeLog.assert_called_once_with("test event", "INFO")

            # the error of a mod is only written in the log
            with mock.patch.object(self.server, "on_event", side_effect=KeyError("secret")):
                assert self.server.emit_event(event) == False
            writeLog.assert_called_with("on_event failed: KeyError", "ERROR")

            writeLog.reset_mock()
            assert self.server.emit_event(MessageSent()) == True
            writeLog.assert_not_called()

            # an event created by on_event is only written in the log
            results = []
            otherEvent = Event(event="other event")
            with mock.patch.object(self.server, "on_event", side_effect=lambda event: results.append(self.server.emit_event(otherEvent))) as onEvent:
                assert self.server.emit_event(event) == True
                onEvent.assert_called_once_with(event)
            assert results == [False]
            writeLog.assert_called_with("other event", "INFO")

    def test_event_text_and_log_level(self):
        assert self.server.get_event_text(Event(event="test event")) == "test event"
        assert self.server.get_event_text(Event(event="test event", subEvent="detail")) == "test event: detail"
        assert self.server.get_event_text(NetworkServerClientConnected(networkServerClientName="kitchen", subEvent="detail")) == "network server client connected: kitchen: detail"
        assert self.server.get_event_log_level(Event()) == "INFO"
        assert self.server.get_event_log_level(Error()) == "ERROR"

    def test_write_log(self):
        assert self.server.write_log("without log") == False

        with tempfile.TemporaryDirectory() as directory:
            # the folder does not exist
            logPath = os.path.join(directory, "logs", "senna", "server.log")
            self.server.logFilePath = logPath
            assert self.server.write_log("first") == True
            self.server.networkServerName = ""
            assert self.server.write_log("second", "ERROR") == True

            entries = LogFileTool.read_log_entries(logPath)
            assert [(entry["message"], entry["level"], entry["sourceName"]) for entry in entries] == [("first", "INFO", "homeAutomationSystem"), ("second", "ERROR", "NetworkServer")]

            # log too big: it becomes an archive
            with mock.patch("classes.networks.networkServer.MAX_LOG_SIZE", 1):
                assert self.server.write_log("third") == True
            assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath)] == ["third"]
            assert len(LogFileTool.get_log_archives(logPath)) == 1

            # a folder can not be a log
            self.server.logFilePath = directory
            assert self.server.write_log("refused") == False

    def test_get_log_file(self):
        assert self.server.get_log_file() is None

        with tempfile.TemporaryDirectory() as directory:
            self.server.logFilePath = os.path.join(directory, "server.log")
            self.server.write_log("first")
            logFile = self.server.get_log_file()
            assert isinstance(logFile, LogFile)
            assert logFile.logEntryCount == 1

    def test_announcements(self):
        self.isolate_discovery()
        assert self.create_server().is_announced() == False
        server = self.create_server(networkServerAddress="0.0.0.0")
        assert server.is_announced() == True
        assert server.start(self.secretKey) == True

        host = NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", self.secretKey, 10)
        assert (host.sennaHostRole, host.hostPort) == ("server", server.networkServerListenedPort)
        assert server.stop() == True

        # the last announcement can still be waiting
        time.sleep(0.1)
        assert NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", self.secretKey, 0.3) is None

    def test_failed_announcements(self):
        self.isolate_discovery()

        with tempfile.TemporaryDirectory() as directory:
            server = self.create_server(networkServerAddress="0.0.0.0", logFilePath=os.path.join(directory, "server.log"))
            server.is_announced = mock.Mock(side_effect=ValueError("secret text"))

            # the server works without its announcements
            assert server.start(self.secretKey) == True
            assert server.start_announcements(threading.Event()) == False

            with open(server.logFilePath, "r", encoding="utf-8") as file:
                text = file.read()
            assert "network server not announced: ValueError" in text
            assert "secret text" not in text
            assert server.stop() == True

    def test_update(self):
        values = {"networkServerName": "updated", "networkServerAddress": "::1", "networkServerPort": 7070, "networkServerMaxClients": 3, "logFilePath": "updated.log", "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.instance, name) == values[name], name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"networkServerPort": -1})

        self.instance.lock()
        assert self.instance.update({"networkServerName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["networkServerName"], data["networkServerAddress"], data["networkServerPort"], data["networkServerMaxClients"], data["logFilePath"]) == ("testServer", "0.0.0.0", 6060, 5, "")
        assert "networkServerIsRunning" not in data

        server = NetworkServer(readOnly=False)
        assert server.from_dict(data) == True
        assert (server.networkServerName, server.networkServerPort) == ("testServer", 6060)

        for badData in (data | {"networkServerPort": "bad", "networkServerName": "refused"}, {"networkServerName": "refused"}, "bad"):
            assert server.from_dict(badData) == False
            assert server.networkServerName == "testServer"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        server._networkServerName = 1
        assert server.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("networkServerName: testServer", "networkServerPort: 6060", "networkServerMaxClients: 5", "logFilePath: ", "networkServerIsRunning: False", "networkServerClientsCount: 0"):
            assert line in text

        self.instance._networkServerName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
