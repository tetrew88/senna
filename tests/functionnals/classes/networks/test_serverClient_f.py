"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientNotFound import ServerClientNotFound
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import NetworkServerClientDisconnected
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientConnected import ServerClientConnected
from classes.networks.serverClient import *
from tests.commons.testHelpers.testClients import *

class RoomClient(ServerClient):
    """
        example of mod: a client which knows its room
    """
    @property
    def room(self):
        return self.extraData.get("room", "")


class RoomServer(RecordingServer):
    """
        example of mod: a server which keeps the room of its clients
    """
    def create_client(self, clientName):
        return RoomClient(serverClientName=clientName, extraData={"room": f"room of {clientName}"}, readOnly=False)


class Test_serverClient_f(NetworkClientTests, unittest.TestCase):
    """
        functional testing class of the ServerClient

            heritage:
                NetworkClientTests

            test scenarios:
                1. A client connects, speaks, leaves, then comes back: the server always knows its state
                2. A mod adds the room of the clients
                3. The server tells the other clients that a client is connected, or that it does not know it
                4. The informations of a client are saved, then loaded
    """

    def setUp(self):
        self.use_short_delays()
        self.secretKey = Message.create_secret_key()
        self.server = self.create_server()

    def test_functional_life_of_a_client(self):
        assert self.server.start(self.secretKey) == True
        assert self.server.get_client("kitchen") is None

        networkClient = self.connect_network_client(self.server)
        client = self.server.get_client("kitchen")
        assert (client.serverClientName, client.serverClientAddress, client.serverClientIsConnected) == ("kitchen", "127.0.0.1", True)
        firstConnection = client.serverClientLastConnectionDatetime
        firstMessage = client.serverClientLastMessageDatetime

        assert networkClient.send_message(Message(messageSubject="hello")) == True
        assert self.wait_until(lambda: len(self.server.messages) == 1) == True
        assert client.serverClientLastMessageDatetime > firstMessage

        # the server keeps what the program writes, even after the disconnection
        client.description = "tablet of the kitchen"
        assert networkClient.stop() == True
        self.wait_event(self.server, NetworkServerClientDisconnected)
        assert self.server.get_client("kitchen") is client
        assert client.serverClientIsConnected == False

        assert networkClient.start(self.secretKey) == True
        assert networkClient.wait_connection(10) == True
        assert self.server.get_clients() == [client]
        assert client.serverClientIsConnected == True
        assert client.serverClientLastConnectionDatetime > firstConnection
        assert client.description == "tablet of the kitchen"

    def test_functional_client_of_a_mod(self):
        server = self.create_server(RoomServer)
        assert server.start(self.secretKey) == True
        self.connect_network_client(server)

        assert type(server.get_client("kitchen")) is RoomClient
        assert server.get_client("kitchen").room == "room of kitchen"

    def test_functional_events_of_a_client(self):
        assert self.server.start(self.secretKey) == True
        networkClient = self.connect_network_client(self.server)
        event = ServerClientConnected(readOnly=False)
        assert event.set_target_from_serverClient(self.server.get_client("kitchen")) == True

        assert self.server.send_event("kitchen", event) == True
        assert self.server.send_event("kitchen", ServerClientNotFound(targetServerClientName="bedroom")) == True
        assert self.wait_until(lambda: len(networkClient.messages) == 2) == True
        received = [message.create_content_instance(networkClient.networkClientRegistry, Event) for message in networkClient.messages]

        assert [type(event) for event in received] == [ServerClientConnected, ServerClientNotFound]
        assert (received[0].targetServerClientName, received[0].targetServerClientIsConnected) == ("kitchen", True)
        assert (received[1].targetServerClientName, received[1].eventCode) == ("bedroom", 404)

    def test_functional_saved_client(self):
        assert self.server.start(self.secretKey) == True
        self.connect_network_client(self.server)
        client = self.server.get_client("kitchen")
        loaded = ServerClient.__init_from_json__(client.to_json())

        assert loaded == client
        assert loaded.uuid == client.uuid
        assert loaded.serverClientLastConnectionDatetime == client.serverClientLastConnectionDatetime
