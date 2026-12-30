"""extra import"""
import socket

"""core imports"""
from classes.tools.networkTools.networkTool import NetworkTool

class ConnectionTests:
    """
        methods shared by the tests of the network classes: real connections, only inside this computer

            each connection created by these methods is closed at the end of the test
    """

    def open_listener(self):
        """
            method used for listen a free port of this computer (return: socket.socket, int (port))
        """
        listener = NetworkTool.start_listening(0)
        self.addCleanup(NetworkTool.close_connection, listener)
        assert listener is not None

        return listener, NetworkTool.get_local_port(listener)

    def open_connections(self):
        """
            method used for open a connection between two programs (return: socket.socket (client), socket.socket (server))
        """
        listener, port = self.open_listener()
        client = NetworkTool.open_connection("127.0.0.1", port)
        self.addCleanup(NetworkTool.close_connection, client)
        server = NetworkTool.accept_connection(listener)
        self.addCleanup(NetworkTool.close_connection, server)
        assert client is not None and server is not None

        return client, server

    def get_closed_port(self):
        """
            method used for get a port that no program listens (the port stays taken during the test: nobody else can listen on it)
        """
        reservedSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.addCleanup(reservedSocket.close)
        reservedSocket.bind(("127.0.0.1", 0))

        return reservedSocket.getsockname()[1]
