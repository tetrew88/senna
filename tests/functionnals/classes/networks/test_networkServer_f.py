"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import NetworkServerClientDisconnected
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


class ModRoutineEvent(Event):
    """
        example of event written by a mod
    """
    pass


class Test_networkServer_f(NetworkServerTests, unittest.TestCase):
    """
        functional testing class of the NetworkServer

            test scenarios:
                1. A client asks something and receives the answer
                2. A routine of the server sends an event to a client which asked nothing
                3. The event of a client is given to the other clients
                4. The event of a mod travels with the registries of the two programs
                5. Several clients speak at the same time: no message is lost or mixed
                6. A client leaves then comes back
                7. The settings are saved, a server is built again from them and works
                8. The log tells the life of the server, without the messages
    """

    def setUp(self):
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server(HomeServer)

    def test_functional_request(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.send(client.create_message("getTemperature"))
        answer = client.receive()
        assert (answer.messageSubject, answer.messageContent) == ("temperature", {"value": 20.5})
        assert answer.check_signature(self.secretKey) == True

    def test_functional_routine(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)

        # the routine works in its own thread, at its own hour
        threading.Timer(0.05, self.server.send_event, ("kitchen", Event(event="routine", subEvent="good night"))).start()
        event = client.receive().create_content_instance(ClassRegistry(), Event)
        assert (event.event, event.subEvent) == ("routine", "good night")

    def test_functional_event_of_a_client(self):
        assert self.server.start(self.secretKey) == True
        kitchen = self.create_client(self.server, "kitchen")
        garage = self.create_client(self.server, "garage")

        event = Event(event="door opened")
        message = Message(messageSender="garage", messageRecipient="homeAutomationSystem", messageSubject="event", readOnly=False)
        assert message.set_content_from_instance(event, ClassRegistry()) == True
        assert message.sign(self.secretKey) == True
        garage.send(message)

        received = kitchen.receive()
        assert received.messageSender == "homeAutomationSystem"
        assert received.create_content_instance(ClassRegistry(), Event).uuid == event.uuid
        assert garage.receive(0.05) is None

    def test_functional_event_of_a_mod(self):
        serverRegistry = ClassRegistry(readOnly=False)
        clientRegistry = ClassRegistry(readOnly=False)
        assert serverRegistry.register_class(ModRoutineEvent) == True
        assert clientRegistry.register_class(ModRoutineEvent) == True

        assert self.server.start(self.secretKey, serverRegistry) == True
        client = self.create_client(self.server)
        assert self.server.send_event("kitchen", ModRoutineEvent(subEvent="good night")) == True
        event = client.receive().create_content_instance(clientRegistry, Event)
        assert type(event) == ModRoutineEvent
        assert event.subEvent == "good night"

    def test_functional_several_clients(self):
        assert self.server.start(self.secretKey) == True
        clients = [self.create_client(self.server, f"client{number}") for number in range(5)]
        sentMessages = {client.name: [client.create_message("work", {"number": number}) for number in range(10)] for client in clients}
        results = {}

        def speak(client):
            for message in sentMessages[client.name]:
                client.send(message)

        def listen(client):
            results[client.name] = [client.receive().messageContent["number"] for number in range(20)]

        # two routines send to all the clients while they speak
        def send_to_all(numbers):
            for number in numbers:
                self.server.send_message_to_all(Message(messageContent={"number": number}))

        works = [threading.Thread(target=speak, args=(client,)) for client in clients]
        works += [threading.Thread(target=listen, args=(client,)) for client in clients]
        works += [threading.Thread(target=send_to_all, args=(numbers,)) for numbers in (range(0, 10), range(10, 20))]
        for work in works:
            work.start()
        for work in works:
            work.join(60)

        assert self.wait_until(lambda: len(self.server.messages) == 50) == True
        for client in clients:
            assert sorted(results[client.name]) == list(range(20))
            received = [message.messageContent["number"] for message in self.server.messages if message.messageSender == client.name]
            assert received == list(range(10))

    def test_functional_client_which_comes_back(self):
        assert self.server.start(self.secretKey) == True
        client = self.create_client(self.server)
        client.close()
        self.wait_event(self.server, NetworkServerClientDisconnected)
        assert self.server.send_event("kitchen", Event()) == False

        client = self.create_client(self.server)
        assert self.server.send_event("kitchen", Event(event="welcome back")) == True
        assert client.receive().messageContent["event"] == "welcome back"

    def test_functional_saved_settings(self):
        server = NetworkServer.__init_from_json__(self.server.to_json())
        self.addCleanup(self.end_server, server)
        assert server.networkServerIsRunning == False
        assert server.start(self.secretKey) == True
        self.create_client(server)
        assert server.networkServerClientsNames == ["kitchen"]

    def test_functional_log(self):
        with tempfile.TemporaryDirectory() as directory:
            self.server.logFilePath = os.path.join(directory, "server.log")
            assert self.server.start(self.secretKey) == True
            client = self.create_client(self.server)
            client.send(client.create_message("getTemperature"))
            assert client.receive() is not None
            assert self.server.stop() == True

            entries = [entry["message"] for entry in LogFileTool.read_log_entries(self.server.logFilePath)]
            assert entries == ["network server started", "network server client connected: kitchen", "network server client disconnected: kitchen", "network server stopped"]
