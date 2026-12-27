"""extra import"""
import time
from unittest import mock

"""core imports"""
from classes.messages.message import Message
from classes.networks.networkClient import *
from classes.networks.networkServer import *
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkTool import NetworkTool

class RecordingServer(NetworkServer):
    """
        server which keeps the messages and the events that it receives
    """
    def __init__(self, *arguments, **attributes):
        NetworkServer.__init__(self, *arguments, **attributes)
        self.messages = []
        self.events = []

    def on_message(self, message):
        self.messages.append(message)

    def on_event(self, event):
        self.events.append(event)


class SimulatedClient:
    """
        program which connects to a server, only inside this computer: it has no protection, the tests can send anything with it
    """
    def __init__(self, server: NetworkServer, secretKey: str, name: str = "kitchen"):
        self.server = server
        self.secretKey = secretKey
        self.name = name
        self.connection = NetworkTool.open_connection("127.0.0.1", server.networkServerListenedPort)
        assert self.connection is not None

    def create_message(self, subject: str = "test", content: dict = None, **attributes):
        """
            method used for create a signed message for the server (return: Message)
        """
        values = {"messageSender": self.name, "messageRecipient": self.server.networkServerName, "messageSubject": subject, "messageContent": content}
        message = Message(**(values | attributes), readOnly=False)
        assert message.sign(self.secretKey) == True

        return message

    def encrypt(self, message: Message):
        """
            method used for get the data of a message, as it travels on the network (return: bytes)
        """
        return EncryptionTool.encrypt_data(message.to_bytes(), self.secretKey)

    def send(self, message: Message):
        return NetworkTool.send_data(self.connection, self.encrypt(message))

    def receive(self, timeout: float = 10):
        """
            method used for wait for a message of the server (return: Message (None if nothing is received))
        """
        data = NetworkTool.receive_data(self.connection, timeout)
        message = None

        if data is not None:
            message = Message.__init_from_bytes__(EncryptionTool.decrypt_data(data, self.secretKey))

        return message

    def identify(self):
        """
            method used for give the name of the client to the server (return: bool (True if the server accepts it))
        """
        self.send(self.create_message(CLIENT_IDENTIFICATION_SUBJECT))
        answer = self.receive()

        return answer is not None and answer.messageSubject == CLIENT_ACCEPTED_SUBJECT and answer.check_signature(self.secretKey)

    def close(self):
        return NetworkTool.close_connection(self.connection)


class NetworkServerTests:
    """
        methods shared by the tests of the NetworkServer: the servers and the clients are closed at the end of the test
    """
    def create_server(self, serverClass: type = RecordingServer, **attributes):
        """
            method used for create a server on a free port, not started (return: NetworkServer)
        """
        server = serverClass(**({"networkServerName": "homeAutomationSystem", "networkServerPort": 0, "readOnly": False} | attributes))
        self.addCleanup(self.end_server, server)

        return server

    def end_server(self, server: NetworkServer):
        server.unlock()
        server.stop()

    def create_client(self, server: NetworkServer, name: str = "kitchen", identify: bool = True):
        """
            method used for connect a client to a started server (return: SimulatedClient)
        """
        client = SimulatedClient(server, self.secretKey, name)
        self.addCleanup(client.close)

        if identify:
            assert client.identify() == True

        return client

    def wait_until(self, condition, timeout: float = 10):
        """
            method used for wait for the work done in the background by a server (return: bool (False if the condition is never true))
        """
        limit = time.monotonic() + timeout

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.01)

        return condition()

    def get_events(self, server: RecordingServer, eventClass: type):
        return [event for event in server.events if type(event) == eventClass]

    def wait_event(self, server: RecordingServer, eventClass: type, count: int = 1):
        """
            method used for wait for an event of the server (return: Event (the last one))
        """
        assert self.wait_until(lambda: len(self.get_events(server, eventClass)) >= count) == True, eventClass

        return self.get_events(server, eventClass)[-1]


class RecordingClient(NetworkClient):
    """
        client which keeps the messages and the events that it receives
    """
    def __init__(self, *arguments, **attributes):
        NetworkClient.__init__(self, *arguments, **attributes)
        self.messages = []
        self.events = []

    def on_message(self, message):
        self.messages.append(message)

    def on_event(self, event):
        self.events.append(event)


class SimulatedServer:
    """
        program which waits for a client, only inside this computer: it has no protection, the tests can send anything with it
    """
    def __init__(self, secretKey: str, name: str = "homeAutomationSystem"):
        self.secretKey = secretKey
        self.name = name
        self.connection = None
        self.listener = NetworkTool.start_listening(0)
        assert self.listener is not None
        self.port = NetworkTool.get_local_port(self.listener)

    def create_message(self, subject: str = "test", content: dict = None, **attributes):
        """
            method used for create a signed message for the client (return: Message)
        """
        values = {"messageSender": self.name, "messageRecipient": "kitchen", "messageSubject": subject, "messageContent": content}
        message = Message(**(values | attributes), readOnly=False)
        assert message.sign(self.secretKey) == True

        return message

    def accept(self):
        """
            method used for wait for the client and read its first message (return: Message)
        """
        self.connection = NetworkTool.accept_connection(self.listener)
        assert self.connection is not None

        return Message.__init_from_bytes__(EncryptionTool.decrypt_data(NetworkTool.receive_data(self.connection), self.secretKey))

    def encrypt(self, message: Message):
        """
            method used for get the data of a message, as it travels on the network (return: bytes)
        """
        return EncryptionTool.encrypt_data(message.to_bytes(), self.secretKey)

    def send(self, message: Message):
        return NetworkTool.send_data(self.connection, self.encrypt(message))

    def close(self):
        NetworkTool.close_connection(self.connection)
        NetworkTool.close_connection(self.listener)


class NetworkClientTests(NetworkServerTests):
    """
        methods shared by the tests of the NetworkClient: the clients and the servers are closed at the end of the test
        (the waits between two tries of connection are very short during the tests)
    """
    def use_short_delays(self):
        for name, value in [("NETWORK_CLIENT_FIRST_DELAY", 0.02), ("NETWORK_CLIENT_MAX_DELAY", 0.1), ("NETWORK_CLIENT_CHECK_INTERVAL", 0.01)]:
            patcher = mock.patch(f"classes.networks.networkClient.{name}", value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def create_network_client(self, port: int = NETWORK_SERVER_PORT, clientClass: type = RecordingClient, **attributes):
        """
            method used for create a client, not started (return: NetworkClient)
        """
        client = clientClass(**({"networkClientName": "kitchen", "networkClientServerName": "homeAutomationSystem", "networkClientServerPort": port, "readOnly": False} | attributes))
        self.addCleanup(self.end_network_client, client)

        return client

    def end_network_client(self, client: NetworkClient):
        client.unlock()
        client.stop()

    def connect_network_client(self, server: NetworkServer, clientClass: type = RecordingClient, **attributes):
        """
            method used for connect a client to a real started server (return: NetworkClient)
        """
        client = self.create_network_client(server.networkServerListenedPort, clientClass, **attributes)
        assert client.start(self.secretKey) == True
        assert client.wait_connection(10) == True

        return client

    def create_simulated_server(self, **attributes):
        """
            method used for create a simulated server (return: SimulatedServer)
        """
        server = SimulatedServer(self.secretKey, **attributes)
        self.addCleanup(server.close)

        return server
