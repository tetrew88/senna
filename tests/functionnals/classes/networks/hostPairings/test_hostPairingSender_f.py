"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testClients import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingSender_f(PairingTests, NetworkClientTests, unittest.TestCase):
    """
        functional testing class of the HostPairingSender

            test scenarios:
                1. The new computer is found by itself, paired, then its program connects to the server of the central computer
    """

    def setUp(self):
        self.prepare_pairing()
        self.use_short_delays()

    def test_functional_new_computer_until_the_server(self):
        receiver = self.create_receiver(hostPairingAddress="0.0.0.0")
        assert receiver.start() == True
        sender = self.create_sender()
        host = sender.find_waiting_hosts(0.5)[0]
        assert sender.pair_host(host.hostAddress, receiver.hostPairingCode, host.hostPort) == True
        assert receiver.wait(10) == True

        # the two programs use the files of their computer
        server = self.create_server()
        assert server.start(SecretKeyTool.read_secret_key(self.centralKeyPath)) == True
        client = self.create_network_client(server.networkServerListenedPort)
        assert client.start(SecretKeyTool.read_secret_key(self.newHostKeyPath)) == True
        assert client.wait_connection(20) == True
