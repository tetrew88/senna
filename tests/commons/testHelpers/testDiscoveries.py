"""extra import"""
import ipaddress
import socket
import time
from unittest import mock

"""core imports"""
from classes.networks.hosts.externalHost import ExternalHost
from classes.tools.networkTools import networkDiscoveryTool as networkDiscoveryToolModule
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool

class DiscoveryTests:
    """
        methods shared by the tests of the discovery: the announcements are real, but they stay inside this computer

            attribute:
                secretKey: key shared by the programs of the tests
    """

    secretKey = "k" * 64

    def isolate_discovery(self):
        """
            method used for replace the network of the computer by a network which only contains itself, with a free port
        """
        reservedSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        reservedSocket.bind(("127.0.0.1", 0))
        self.discoveryPort = reservedSocket.getsockname()[1]
        reservedSocket.close()

        # 32: the last address of this network, which receives the announcements, is the computer itself
        self.networks = [{"address": "127.0.0.1", "network": ipaddress.IPv4Network("127.0.0.1/32")}]
        self.replace(networkDiscoveryToolModule, "NETWORK_DISCOVERY_PORT", self.discoveryPort)
        self.replace(networkDiscoveryToolModule, "NETWORK_ANNOUNCEMENT_INTERVAL", 0.05)
        self.replace(networkDiscoveryToolModule, "NETWORK_SEARCH_DELAY", 0.0)
        self.replace(NetworkDiscoveryTool, "get_local_networks", lambda: self.networks)

    def replace(self, target, name: str, value):
        """
            method used for replace a value or a method until the end of the test
        """
        patcher = mock.patch.object(target, name, value)
        patcher.start()
        self.addCleanup(patcher.stop)

    def send_packet(self, data: bytes):
        """
            method used for send any data to the port of the announcements
        """
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
            sender.sendto(data, ("127.0.0.1", self.discoveryPort))

    def create_external_host(self, address: str, name: str = "", macAddress: str = "a4:2b:b0:01:02:03"):
        """
            method used for create a computer found by a search
        """
        return ExternalHost(externalHostMacAddress=macAddress, hostName=name, hostAddress=address, hostState="reachable", readOnly=False)

    def wait_until(self, condition, timeout: float = 10):
        """
            method used for wait until a condition is true (return: bool)
        """
        limit = time.monotonic() + timeout

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.01)

        return condition()
