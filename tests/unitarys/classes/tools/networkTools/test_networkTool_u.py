"""extra import"""
import os
import socket
import threading
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.networkTools import networkTool as networkToolModule
from classes.tools.networkTools.networkTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testConnections import *

class Test_networkTool_u(ConnectionTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkTool

            heritage:
                ConnectionTests
                CommonClassTests_u

            attribute:
                networkTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        init methods
                        check methods
                        find methods
                        get methods
                        is methods
                        connection methods
                        data methods
                        connection protection methods

                portability cases (the other systems are simulated):
                    port taken on Windows
                    options of the connections of each system
    """

    coreClass = NetworkTool

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.networkTool = NetworkTool(
            id=1,
            toolId=10,
            toolConfig={"timeout": 5},
            readOnly=False
        )
        self.instance = self.networkTool

    def test_class_conformity(self):
        assert isinstance(self.networkTool, NetworkTool)
        assert isinstance(self.networkTool, Tool)
        assert self.networkTool.isConform == True

    def test_creation(self):
        assert self.networkTool.toolId == 10
        assert self.networkTool.toolType == "networkTool"
        assert self.networkTool.toolName == "NetworkTool"
        assert self.networkTool.toolVersion == "1.0.0"
        assert self.networkTool.toolConfig == {"timeout": 5}
        assert self.networkTool.classType == "NetworkTool"
        assert self.networkTool.className == "NetworkTool"
        assert self.networkTool.description == "instance of network tool"
        assert NetworkTool().toolId == 1
        assert NetworkTool().readOnly == True

        with self.assertRaises(TypeError):
            NetworkTool(toolId="bad")

    ###static methods###
    """check methods"""
    def test_check_port_conformity(self):
        for port in [1, 80, 5050, 65535]:
            assert NetworkTool.check_port_conformity(port) == True, port
        for port in [0, -1, 65536, True, "80", 80.0, None]:
            assert NetworkTool.check_port_conformity(port) == False, port

    def test_check_host_conformity(self):
        for host in ["127.0.0.1", "::1", "raspberry", "raspberry.local", "a" * 253]:
            assert NetworkTool.check_host_conformity(host) == True, host
        for host in ["", " ", "rasp berry", "raspberry\n", "rasp\x00berry", "a" * 254, b"raspberry", 12, None]:
            assert NetworkTool.check_host_conformity(host) == False, host

    def test_check_address_conformity(self):
        for address in ["127.0.0.1", "0.0.0.0", "192.168.1.10", "::1", "::"]:
            assert NetworkTool.check_address_conformity(address) == True, address
        for address in ["", "raspberry", "256.0.0.1", "127.0.0", 2130706433, b"\x7f\x00\x00\x01", None]:
            assert NetworkTool.check_address_conformity(address) == False, address

    def test_check_timeout_conformity(self):
        for timeout in [0.1, 1, 86400]:
            assert NetworkTool.check_timeout_conformity(timeout) == True, timeout
        for timeout in [0, -1, 86401, float("nan"), float("inf"), True, "1", None]:
            assert NetworkTool.check_timeout_conformity(timeout) == False, timeout

    def test_check_size_conformity(self):
        for size in [0, 1, 256 ** 4 - 1]:
            assert NetworkTool.check_size_conformity(size) == True, size
        for size in [-1, 256 ** 4, False, "1", 1.0, None]:
            assert NetworkTool.check_size_conformity(size) == False, size

    def test_check_connection_conformity(self):
        client, server = self.open_connections()
        assert NetworkTool.check_connection_conformity(client) == True

        client.close()
        for badConnection in [client, "connection", 12, None]:
            assert NetworkTool.check_connection_conformity(badConnection) == False

    """find methods"""
    def test_find_host_addresses(self):
        assert NetworkTool.find_host_addresses("127.0.0.1") == ["127.0.0.1"]

        for badHost in ["", "rasp berry", 12, None]:
            assert NetworkTool.find_host_addresses(badHost) == []

        # the answers of the system are simulated: two times the same address, and an ipv6 address of the network card 3
        answers = [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.10", 0)),
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.10", 0)),
            (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("fe80::1", 0, 0, 3)),
            (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("fe80::2%eth0", 0, 0, 3)),
            (socket.AF_INET6, socket.SOCK_STREAM, 6, "", ("2001:db8::1", 0, 0, 0))
        ]
        with mock.patch.object(socket, "getaddrinfo", return_value=answers):
            assert NetworkTool.find_host_addresses("raspberry") == ["192.0.2.10", "fe80::1%3", "fe80::2%eth0", "2001:db8::1"]

        for error in (socket.gaierror(), UnicodeError()):
            with mock.patch.object(socket, "getaddrinfo", side_effect=error):
                assert NetworkTool.find_host_addresses("raspberry") == []

    """get methods"""
    def test_get_host_state(self):
        listener, port = self.open_listener()
        assert NetworkTool.get_host_state("127.0.0.1", port) == "connected"

        # the connection of the test is closed
        server = NetworkTool.accept_connection(listener)
        self.addCleanup(NetworkTool.close_connection, server)
        assert NetworkTool.receive_data(server, 5) is None
        assert NetworkTool.check_connection_conformity(server) == False

        assert NetworkTool.get_host_state("127.0.0.1", self.get_closed_port()) == "refused"
        assert NetworkTool.get_host_state("127.0.0.1", 0) == ""

    def test_get_host_response(self):
        listener, port = self.open_listener()
        response = NetworkTool.get_host_response("127.0.0.1", port)
        assert response["state"] == "connected"
        assert 0 <= response["responseTime"] < 5

        # the connection of the test is closed
        server = NetworkTool.accept_connection(listener)
        self.addCleanup(NetworkTool.close_connection, server)
        assert NetworkTool.receive_data(server, 5) is None
        assert NetworkTool.check_connection_conformity(server) == False

        assert NetworkTool.get_host_response("127.0.0.1", self.get_closed_port()) == {"state": "refused", "responseTime": -1.0}
        assert NetworkTool.get_host_response("127.0.0.1", 0) == {"state": "", "responseTime": -1.0}

    def test_get_addresses_and_ports(self):
        client, server = self.open_connections()

        assert NetworkTool.get_local_address(client) == "127.0.0.1"
        assert NetworkTool.get_remote_address(client) == "127.0.0.1"
        assert NetworkTool.get_remote_port(client) == NetworkTool.get_local_port(server)
        assert NetworkTool.get_local_port(client) == NetworkTool.get_remote_port(server)
        assert NetworkTool.get_local_port(client) != NetworkTool.get_local_port(server)

        # a listened port is connected to nobody
        listener, port = self.open_listener()
        assert NetworkTool.get_local_port(listener) == port
        assert NetworkTool.get_remote_address(listener) == ""
        assert NetworkTool.get_remote_port(listener) == -1

        client.close()
        for badConnection in [client, None]:
            assert NetworkTool.get_local_address(badConnection) == ""
            assert NetworkTool.get_local_port(badConnection) == -1
            assert NetworkTool.get_remote_address(badConnection) == ""
            assert NetworkTool.get_remote_port(badConnection) == -1

        # the system refuses to give the informations
        brokenConnection = mock.Mock(spec=socket.socket)
        brokenConnection.fileno.return_value = 10
        brokenConnection.getsockname.side_effect = OSError()
        assert NetworkTool.get_local_address(brokenConnection) == ""
        assert NetworkTool.get_local_port(brokenConnection) == -1

    """is methods"""
    def test_is_port_open_and_is_host_online(self):
        for state, portIsOpen, hostIsOnline in [("connected", True, True), ("refused", False, True), ("timeout", False, False), ("unreachable", False, False), ("unknownHost", False, False), ("", False, False)]:
            with mock.patch.object(NetworkTool, "get_host_state", return_value=state) as getHostState:
                assert NetworkTool.is_port_open("raspberry", 5050, 2) == portIsOpen, state
                assert NetworkTool.is_host_online("raspberry", 5050, 2) == hostIsOnline, state
                assert getHostState.call_args_list == [mock.call("raspberry", 5050, 2)] * 2

    def test_is_connection_alive(self):
        client, server = self.open_connections()
        assert NetworkTool.is_connection_alive(client) == True

        # the data which waits is not lost
        assert NetworkTool.send_data(client, b"data") == True
        assert server.recv(1, socket.MSG_PEEK) == b"\x00"
        assert NetworkTool.is_connection_alive(server) == True
        assert NetworkTool.receive_data(server) == b"data"

        # the other program closes: recv waits until the end arrives, without taking it
        NetworkTool.close_connection(client)
        assert server.recv(1, socket.MSG_PEEK) == b""
        assert NetworkTool.is_connection_alive(server) == False

        listener, port = self.open_listener()
        for badConnection in [client, listener, None]:
            assert NetworkTool.is_connection_alive(badConnection) == False

    def test_is_connection_alive_simulated(self):
        connection = mock.Mock(spec=socket.socket)
        connection.fileno.return_value = 10
        connection.getpeername.return_value = ("192.0.2.10", 5050)

        with mock.patch.object(selectors, "DefaultSelector") as selector:
            selector.return_value.__enter__.return_value.select.return_value = ["readable"]

            # data taken by another thread, computer which does not answer anymore, connection cut
            for error, isAlive in [(TimeoutError(), True), (TimeoutError(110, "timed out"), False), (ConnectionResetError(), False)]:
                connection.recv.side_effect = error
                assert NetworkTool.is_connection_alive(connection) == isAlive, error

    """connection methods"""
    def test_open_connection(self):
        listener, port = self.open_listener()
        connection = NetworkTool.open_connection("127.0.0.1", port)
        self.addCleanup(NetworkTool.close_connection, connection)
        assert NetworkTool.is_connection_alive(connection) == True

        assert NetworkTool.open_connection("127.0.0.1", self.get_closed_port()) is None
        for host, port, timeout in [("", port, 1), ("127.0.0.1", 0, 1), ("127.0.0.1", port, 0)]:
            assert NetworkTool.open_connection(host, port, timeout) is None

    def test_start_listening(self):
        listener, port = self.open_listener()
        assert port > 0
        # by default, the port is not visible from the other computers
        assert NetworkTool.get_local_address(listener) == "127.0.0.1"

        # port already listened
        assert NetworkTool.start_listening(port) is None

        # the port can be used again when it is closed
        assert NetworkTool.close_connection(listener) == True
        newListener = NetworkTool.start_listening(port)
        self.addCleanup(NetworkTool.close_connection, newListener)
        assert NetworkTool.get_local_port(newListener) == port

        for badPort in [-1, 65536, False, "5050", None]:
            assert NetworkTool.start_listening(badPort) is None, badPort
        for badAddress in ["", "raspberry", None]:
            assert NetworkTool.start_listening(0, badAddress) is None, badAddress

    def test_start_listening_ipv6(self):
        # simulated: some computers do not have ipv6
        with mock.patch.object(networkToolModule.socket, "socket") as socketClass:
            listener = NetworkTool.start_listening(5050, "::1")

        assert listener is socketClass.return_value
        assert socketClass.call_args == mock.call(socket.AF_INET6, socket.SOCK_STREAM)
        assert mock.call(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1) in listener.setsockopt.call_args_list
        assert listener.bind.call_args == mock.call(("::1", 5050))

    def test_start_listening_of_each_system(self):
        for systemName, option in [("nt", getattr(socket, "SO_EXCLUSIVEADDRUSE", -5)), ("posix", socket.SO_REUSEADDR)]:
            with mock.patch.object(networkToolModule.socket, "socket") as socketClass, mock.patch.object(networkToolModule.os, "name", systemName):
                listener = NetworkTool.start_listening(5050)

            assert listener.setsockopt.call_args_list == [mock.call(socket.SOL_SOCKET, option, 1)], systemName

    def test_accept_connection(self):
        listener, port = self.open_listener()

        # nobody connects: the port stays open
        assert NetworkTool.accept_connection(listener, 0.05) is None
        assert NetworkTool.check_connection_conformity(listener) == True

        clients = [NetworkTool.open_connection("127.0.0.1", port) for number in range(2)]
        for client in clients:
            self.addCleanup(NetworkTool.close_connection, client)
            server = NetworkTool.accept_connection(listener)
            self.addCleanup(NetworkTool.close_connection, server)
            assert NetworkTool.get_remote_port(server) == NetworkTool.get_local_port(client)

        assert NetworkTool.accept_connection(None) is None
        assert NetworkTool.accept_connection(listener, 0) is None

    def test_close_connection(self):
        client, server = self.open_connections()
        assert NetworkTool.close_connection(client) == True
        assert NetworkTool.close_connection(client) == True
        assert NetworkTool.check_connection_conformity(client) == False

        for badConnection in ["connection", None]:
            assert NetworkTool.close_connection(badConnection) == False

        brokenConnection = mock.Mock(spec=socket.socket)
        brokenConnection.close.side_effect = OSError()
        assert NetworkTool.close_connection(brokenConnection) == False

    """data methods"""
    def test_send_data_and_receive_data(self):
        client, server = self.open_connections()

        # several data sent before the first reading: they are not mixed
        contents = [b"first", b"", "été 日本".encode("utf-8"), b"\x00\xff" * 10]
        for content in contents:
            assert NetworkTool.send_data(client, content) == True
        for content in contents:
            assert NetworkTool.receive_data(server) == content

        # in the other direction
        assert NetworkTool.send_data(server, b"answer") == True
        assert NetworkTool.receive_data(client) == b"answer"

    def test_send_data_refused(self):
        client, server = self.open_connections()

        for data in ["text", None, bytearray(b"data"), b"12345"]:
            assert NetworkTool.send_data(client, data, maxSize=4) == False, data
        assert NetworkTool.send_data(client, b"data", timeout=0) == False
        assert NetworkTool.send_data(client, b"data", maxSize=-1) == False
        assert NetworkTool.send_data(None, b"data") == False

        # nothing was sent and the connection still works
        assert NetworkTool.send_data(client, b"1234", maxSize=4) == True
        assert NetworkTool.receive_data(server) == b"1234"

    def test_send_data_failed(self):
        client, server = self.open_connections()

        # the other program reads nothing: the memory of the connection is full before the end
        assert NetworkTool.send_data(client, b"0" * 50000000, timeout=0.3, maxSize=50000000) == False
        assert NetworkTool.check_connection_conformity(client) == False

    def test_receive_data_nothing(self):
        client, server = self.open_connections()

        # nothing arrives: the connection still works
        assert NetworkTool.receive_data(server, 0.05) is None
        assert NetworkTool.send_data(client, b"data") == True
        assert NetworkTool.receive_data(server) == b"data"

        assert NetworkTool.receive_data(server, 0) is None
        assert NetworkTool.receive_data(server, maxSize=-1) is None
        assert NetworkTool.receive_data(None) is None
        assert NetworkTool.check_connection_conformity(server) == True

        # the other program closes the connection
        NetworkTool.close_connection(client)
        assert NetworkTool.receive_data(server) is None
        assert NetworkTool.check_connection_conformity(server) == False

    def test_receive_data_refused(self):
        # size not complete, data not complete, data too big
        for content in [b"\x00\x00", b"\x00\x00\x00\x05abc", b"\x00\x00\x00\x0bhello world"]:
            client, server = self.open_connections()
            client.sendall(content)

            with mock.patch.object(networkToolModule, "NETWORK_TRANSFER_TIMEOUT", 0.05):
                assert NetworkTool.receive_data(server, maxSize=10) is None, content
            assert NetworkTool.check_connection_conformity(server) == False, content

    """connection protection methods"""
    def test_try_connection(self):
        listener, port = self.open_listener()
        result = NetworkTool.try_connection("127.0.0.1", port)
        self.addCleanup(NetworkTool.close_connection, result["connection"])
        assert result["state"] == "connected"
        assert 0 <= result["responseTime"] < 5
        assert NetworkTool.is_connection_alive(result["connection"]) == True

        for host, badPort, timeout in [("", port, 1), ("127.0.0.1", 0, 1), ("127.0.0.1", port, 0)]:
            assert NetworkTool.try_connection(host, badPort, timeout) == {"connection": None, "state": "", "responseTime": -1.0}

        with mock.patch.object(NetworkTool, "find_host_addresses", return_value=[]):
            assert NetworkTool.try_connection("raspberry", port) == {"connection": None, "state": "unknownHost", "responseTime": -1.0}

    def test_try_connection_several_addresses(self):
        refused, slow, unreachable = ConnectionRefusedError(), TimeoutError(), OSError()

        with mock.patch.object(NetworkTool, "find_host_addresses", return_value=["192.0.2.1", "192.0.2.2"]):
            # the most precise state is kept
            for errors, state in [
                ((refused, slow), "refused"), ((slow, refused), "refused"), ((refused, unreachable), "refused"),
                ((slow, unreachable), "timeout"), ((unreachable, slow), "timeout"), ((unreachable, unreachable), "unreachable")
            ]:
                with mock.patch.object(networkToolModule.socket, "create_connection", side_effect=errors):
                    assert NetworkTool.try_connection("raspberry", 5050) == {"connection": None, "state": state, "responseTime": -1.0}, errors

            # the second address works, and the two addresses share the timeout
            with mock.patch.object(networkToolModule.socket, "create_connection", side_effect=(slow, "connection")) as createConnection:
                result = NetworkTool.try_connection("raspberry", 5050, 4)
                assert (result["connection"], result["state"]) == ("connection", "connected")
                assert result["responseTime"] >= 0
                assert createConnection.call_args_list == [mock.call(("192.0.2.1", 5050), 2), mock.call(("192.0.2.2", 5050), 2)]

            # the first address works: the second one is not tried
            with mock.patch.object(networkToolModule.socket, "create_connection", return_value="connection") as createConnection:
                assert NetworkTool.try_connection("raspberry", 5050)["state"] == "connected"
                assert createConnection.call_count == 1

    def test_configure_connection(self):
        client, server = self.open_connections()
        assert NetworkTool.configure_connection(client) == True
        assert client.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY) != 0
        assert client.getsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE) != 0
        assert NetworkTool.configure_connection(None) == False

    def test_configure_connection_of_each_system(self):
        connection = mock.Mock(spec=socket.socket)
        connection.fileno.return_value = 10

        # Linux and Windows, macOS, old system without these options
        for optionNames, count in [(["TCP_KEEPIDLE", "TCP_KEEPINTVL", "TCP_KEEPCNT"], 5), (["TCP_KEEPALIVE", "TCP_KEEPINTVL", "TCP_KEEPCNT"], 5), ([], 2)]:
            simulatedSocket = mock.Mock(spec=["socket", "IPPROTO_TCP", "SOL_SOCKET", "TCP_NODELAY", "SO_KEEPALIVE", *optionNames])
            simulatedSocket.socket = socket.socket
            connection.setsockopt.reset_mock()

            with mock.patch.object(networkToolModule, "socket", simulatedSocket):
                assert NetworkTool.configure_connection(connection) == True
            assert connection.setsockopt.call_count == count, optionNames

        # an option refused does not prevent the others
        connection.setsockopt.reset_mock()
        connection.setsockopt.side_effect = OSError()
        assert NetworkTool.configure_connection(connection) == False
        assert connection.setsockopt.call_count > 1

    def test_send_bytes(self):
        client, server = self.open_connections()
        assert NetworkTool.send_bytes(client, b"data", 1) == True
        assert NetworkTool.receive_bytes(server, 4, 1) == b"data"
        assert NetworkTool.send_bytes(client, "data", 1) == False
        assert NetworkTool.send_bytes(client, b"data", 0) == False
        assert NetworkTool.send_bytes(None, b"data", 1) == False

        # the timeout changed by another thread is ignored, a lost connection stops the sending
        connection = mock.Mock(spec=socket.socket)
        connection.fileno.return_value = 10
        connection.send.side_effect = [2, TimeoutError(), 2]
        assert NetworkTool.send_bytes(connection, b"data", 5) == True
        assert connection.send.call_args_list == [mock.call(b"data"), mock.call(b"ta"), mock.call(b"ta")]

        connection.send.side_effect = [2, ConnectionResetError()]
        assert NetworkTool.send_bytes(connection, b"data", 5) == False

    def test_receive_bytes(self):
        client, server = self.open_connections()
        client.sendall(b"12345")
        assert NetworkTool.receive_bytes(server, 0, 1) == b""
        assert NetworkTool.receive_bytes(server, 3, 1) == b"123"
        # timeout: the bytes already received are given, the connection stays open
        assert NetworkTool.receive_bytes(server, 3, 0.1) == b"45"
        assert NetworkTool.check_connection_conformity(server) == True

        for connection, size, timeout in [(None, 1, 1), (server, -1, 1), (server, 1, 0)]:
            assert NetworkTool.receive_bytes(connection, size, timeout) == b""

        # connection cut suddenly
        brokenConnection = mock.Mock(spec=socket.socket)
        brokenConnection.fileno.return_value = 10
        brokenConnection.recv.side_effect = [b"1", ConnectionResetError()]
        assert NetworkTool.receive_bytes(brokenConnection, 3, 1) == b"1"
        assert brokenConnection.close.called == True

    def test_close_wakes_up_the_wait(self):
        client, server = self.open_connections()
        results = []
        thread = threading.Thread(target=lambda: results.append(NetworkTool.receive_data(server, 30)))
        thread.start()

        NetworkTool.close_connection(client)
        thread.join(10)
        assert thread.is_alive() == False
        assert results == [None]
