"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import NetworkClientConnected
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import NetworkClientDisconnected
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import NetworkServerClientConnected
from tests.commons.testHelpers.testClients import *

class HomeServer(RecordingServer):
    """
        example of server written by a program: it answers to a request, and it gives the events of a client to the other ones
    """
    def on_message(self, message):
        RecordingServer.on_message(self, message)

        if message.messageSubject == "getTemperature":
            self.send_message(message.messageSender, Message(messageSubject="temperature", messageContent={"value": 20.5}))

        event = message.create_content_instance(self.networkServerRegistry, Event)

        if event is not None:
            for clientName in self.networkServerClientsNames:
                if clientName != message.messageSender:
                    self.send_event(clientName, event)


class WelcomeServer(RecordingServer):
    """
        example of server which sends an event to a client as soon as it connects
    """
    def on_event(self, event):
        RecordingServer.on_event(self, event)

        if isinstance(event, NetworkServerClientConnected):
            self.send_event(event.networkServerClientName, Event(event="welcome"))


class RoomClient(RecordingClient):
    """
        example of client written by a program: it asks the temperature at each connection, and it keeps the events of the server
    """
    def __init__(self, *arguments, **attributes):
        RecordingClient.__init__(self, *arguments, **attributes)
        self.receivedEvents = []

    def on_event(self, event):
        RecordingClient.on_event(self, event)

        if isinstance(event, NetworkClientConnected):
            self.send_message(Message(messageSubject="getTemperature"))

    def on_message(self, message):
        RecordingClient.on_message(self, message)
        event = message.create_content_instance(self.networkClientRegistry, Event)

        if event is not None:
            self.receivedEvents.append(event)


class ModRoutineEvent(Event):
    """
        example of event written by a mod
    """
    pass


class Test_networkClient_f(NetworkClientTests, unittest.TestCase):
    """
        functional testing class of the NetworkClient, always with the real NetworkServer

            test scenarios:
                1. A client asks something and receives the answer
                2. A routine of the server sends an event to a client which asked nothing
                3. The event of a client arrives to another client, through the server
                4. The event of a mod travels with the registries of the two programs
                5. The client starts before the server, and connects when the server starts
                6. The server restarts: the client connects again by itself
                7. The server sends an event during the connection of the client
                8. Several clients speak at the same time: no message is lost or mixed
                9. The settings are saved, a client is built again from them and works
                10. The log tells the life of the client, without the messages
    """

    def setUp(self):
        self.use_short_delays()
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server(HomeServer)

    def test_functional_request(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server, RoomClient)
        assert self.wait_until(lambda: len(client.messages) == 1) == True
        assert (client.messages[0].messageSubject, client.messages[0].messageContent) == ("temperature", {"value": 20.5})

    def test_functional_routine(self):
        assert self.server.start(self.secretKey) == True
        client = self.connect_network_client(self.server, RoomClient)

        # the routine works in its own thread, at its own hour
        threading.Timer(0.05, self.server.send_event, ("kitchen", Event(event="routine", subEvent="good night"))).start()
        assert self.wait_until(lambda: len(client.receivedEvents) == 1) == True
        assert (client.receivedEvents[0].event, client.receivedEvents[0].subEvent) == ("routine", "good night")

    def test_functional_event_for_another_client(self):
        assert self.server.start(self.secretKey) == True
        kitchen = self.connect_network_client(self.server, RoomClient)
        garage = self.connect_network_client(self.server, RoomClient, networkClientName="garage")
        event = Event(event="door opened")
        assert garage.send_event(event) == True
        assert self.wait_until(lambda: len(kitchen.receivedEvents) == 1) == True
        assert kitchen.receivedEvents[0].uuid == event.uuid
        assert kitchen.messages[-1].messageSender == "homeAutomationSystem"
        assert garage.receivedEvents == []

    def test_functional_event_of_a_mod(self):
        serverRegistry = ClassRegistry(readOnly=False)
        clientRegistry = ClassRegistry(readOnly=False)
        assert serverRegistry.register_class(ModRoutineEvent) == True
        assert clientRegistry.register_class(ModRoutineEvent) == True

        assert self.server.start(self.secretKey, serverRegistry) == True
        client = self.create_network_client(self.server.networkServerListenedPort, RoomClient)
        assert client.start(self.secretKey, clientRegistry) == True
        assert client.wait_connection(10) == True
        assert self.server.send_event("kitchen", ModRoutineEvent(subEvent="good night")) == True
        assert self.wait_until(lambda: len(client.receivedEvents) == 1) == True
        assert type(client.receivedEvents[0]) == ModRoutineEvent
        assert client.send_event(ModRoutineEvent(subEvent="done")) == True
        assert self.wait_until(lambda: len(self.server.messages) >= 1 and self.server.messages[-1].messageContentName != "") == True
        assert type(self.server.messages[-1].create_content_instance(serverRegistry, Event)) == ModRoutineEvent

    def test_functional_client_before_the_server(self):
        # a free port, known before the start of the server
        assert self.server.start(self.secretKey) == True
        port = self.server.networkServerListenedPort
        assert self.server.stop() == True

        client = self.create_network_client(port)
        assert client.start(self.secretKey) == True
        assert client.wait_connection(0.1) == False
        self.server.networkServerPort = port
        assert self.server.start(self.secretKey) == True
        assert client.wait_connection(10) == True
        assert client.send_message(Message(messageSubject="hello")) == True

    def test_functional_restart_of_the_server(self):
        assert self.server.start(self.secretKey) == True
        self.server.networkServerPort = self.server.networkServerListenedPort
        client = self.connect_network_client(self.server, RoomClient)

        # the client asks the temperature at each connection: the server answers before each stop
        def get_temperatures_count():
            return len([message for message in client.messages if message.messageSubject == "temperature"])

        assert self.wait_until(lambda: get_temperatures_count() == 1) == True

        for number in range(2, 4):
            assert self.server.stop() == True
            self.wait_event(client, NetworkClientDisconnected, number - 1)
            assert client.send_message(Message()) == False
            assert self.server.start(self.secretKey) == True
            self.wait_event(client, NetworkClientConnected, number)
            assert self.server.send_event("kitchen", Event(event="welcome back")) == True
            assert self.wait_until(lambda: len(client.receivedEvents) == number - 1) == True
            assert self.wait_until(lambda: get_temperatures_count() == number) == True

    def test_functional_event_during_the_connection(self):
        server = self.create_server(WelcomeServer)
        assert server.start(self.secretKey) == True
        client = self.connect_network_client(server, RoomClient)
        assert self.wait_until(lambda: len(client.receivedEvents) == 1) == True
        assert client.receivedEvents[0].event == "welcome"
        assert len(self.get_events(client, NetworkClientConnected)) == 1

    def test_functional_several_clients(self):
        assert self.server.start(self.secretKey) == True
        clients = [self.connect_network_client(self.server, networkClientName=f"client{number}") for number in range(5)]

        def speak(client, numbers):
            for number in numbers:
                client.send_message(Message(messageContent={"number": number}))

        def send_to_all():
            for number in range(20):
                self.server.send_message_to_all(Message(messageContent={"number": number}))

        # each client speaks with two threads at the same time
        works = [threading.Thread(target=speak, args=(client, numbers)) for client in clients for numbers in (range(0, 10), range(10, 20))]
        works.append(threading.Thread(target=send_to_all))
        for work in works:
            work.start()
        for work in works:
            work.join(60)

        assert self.wait_until(lambda: len(self.server.messages) == 100) == True
        for client in clients:
            assert self.wait_until(lambda: len(client.messages) == 20) == True
            assert [message.messageContent["number"] for message in client.messages] == list(range(20))
            received = [message.messageContent["number"] for message in self.server.messages if message.messageSender == client.networkClientName]
            assert sorted(received) == list(range(20))

    def test_functional_saved_settings(self):
        assert self.server.start(self.secretKey) == True
        settings = self.create_network_client(self.server.networkServerListenedPort).to_json()
        client = NetworkClient.__init_from_json__(settings)
        self.addCleanup(self.end_network_client, client)
        assert client.networkClientIsRunning == False
        assert client.start(self.secretKey) == True
        assert client.wait_connection(10) == True
        assert self.server.networkServerClientsNames == ["kitchen"]

    def test_functional_log(self):
        with tempfile.TemporaryDirectory() as directory:
            logPath = os.path.join(directory, "client.log")
            assert self.server.start(self.secretKey) == True
            client = self.connect_network_client(self.server, RoomClient, logFilePath=logPath)
            assert self.wait_until(lambda: len(client.messages) == 1) == True
            assert client.stop() == True

            entries = [entry["message"] for entry in LogFileTool.read_log_entries(logPath)]
            assert entries == ["network client started", "network client connected", "network client disconnected", "network client stopped"]
