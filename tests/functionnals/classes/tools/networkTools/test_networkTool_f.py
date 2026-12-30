"""extra import"""
import threading
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkToolError import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonToolTests_f import *
from tests.commons.testHelpers.testConnections import *

class Test_networkTool_f(ConnectionTests, CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkTool

            heritage:
                ConnectionTests
                CommonToolTests_f

            test scenarios:
                program which answers to several other programs
                biggest accepted data
                event sent from a program to another
                program which stops and starts again on the same port
                the two directions at the same time
    """

    coreClass = NetworkTool

    def setUp(self):
        self.baseData = {"id": 3201, "toolId": 102, "toolVersion": "1.0.0", "toolConfig": {"port": 5050}, "readOnly": False}

    def test_scenario_several_programs(self):
        listener, port = self.open_listener()

        def answer():
            for number in range(3):
                connection = NetworkTool.accept_connection(listener)
                NetworkTool.send_data(connection, b"answer to " + NetworkTool.receive_data(connection))
                NetworkTool.close_connection(connection)

        thread = threading.Thread(target=answer)
        thread.start()

        for name in [b"domotique", b"nas", b"centre"]:
            connection = NetworkTool.open_connection("127.0.0.1", port)
            assert NetworkTool.send_data(connection, name) == True
            assert NetworkTool.receive_data(connection) == b"answer to " + name

            # the server closes the connection after its answer
            assert NetworkTool.receive_data(connection) is None
            assert NetworkTool.is_connection_alive(connection) == False

        thread.join(10)
        assert thread.is_alive() == False

    def test_scenario_biggest_data(self):
        client, server = self.open_connections()
        data = bytes(range(256)) * (MAX_NETWORK_DATA_SIZE // 256)
        results = []

        thread = threading.Thread(target=lambda: results.append(NetworkTool.send_data(client, data)))
        thread.start()
        assert NetworkTool.receive_data(server) == data
        thread.join(10)
        assert results == [True]

    def test_scenario_event_between_two_programs(self):
        client, server = self.open_connections()
        error = NetworkToolError(networkPort=5050, networkAction="connect", eventCode=408, readOnly=False)
        assert error.set_target_from_tool(NetworkTool(id=12)) == True

        assert NetworkTool.send_data(client, error.to_bytes()) == True
        receivedError = NetworkToolError.__init_from_bytes__(NetworkTool.receive_data(server))
        assert receivedError == error
        assert receivedError.networkAction == "connect"
        assert receivedError.targetId == 12

    def test_scenario_program_starts_again(self):
        listener, port = self.open_listener()
        client = NetworkTool.open_connection("127.0.0.1", port)
        server = NetworkTool.accept_connection(listener)

        # the program stops: the client notices it
        NetworkTool.close_connection(server)
        NetworkTool.close_connection(listener)
        assert NetworkTool.receive_data(client) is None
        assert NetworkTool.is_port_open("127.0.0.1", port) == False

        # the program starts again: the client connects again
        newListener = NetworkTool.start_listening(port)
        self.addCleanup(NetworkTool.close_connection, newListener)
        assert newListener is not None
        assert NetworkTool.is_port_open("127.0.0.1", port) == True

    def test_scenario_two_directions(self):
        client, server = self.open_connections()
        receivedByClient = []

        def receive():
            while len(receivedByClient) < 200:
                receivedByClient.append(NetworkTool.receive_data(client))

        thread = threading.Thread(target=receive)
        thread.start()

        # the client sends while its other thread receives on the same connection
        for number in range(200):
            assert NetworkTool.send_data(client, str(number).encode()) == True
            assert NetworkTool.receive_data(server) == str(number).encode()
            assert NetworkTool.send_data(server, str(-number).encode()) == True

        thread.join(10)
        assert receivedByClient == [str(-number).encode() for number in range(200)]
