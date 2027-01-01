"""extra import"""
import threading
import unittest

"""core imports"""
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingSender_s(PairingTests, unittest.TestCase):
    """
        security testing class of the HostPairingSender

            test scenarios:
                1. A false computer which does not know the code never receives the secret key
                2. Somebody placed between the two computers can not read or receive the secret key
                3. A false computer which sends back the data of the central computer is refused
                4. Bad values never raise an exception
    """

    def setUp(self):
        self.prepare_pairing()
        self.sender = self.create_sender()

    def start_false_host(self, answer):
        """
            method used for start a false new computer, which keeps all that it receives
            (answer: method called with the connection and the list of the received data)
        """
        listener = NetworkTool.start_listening(0)
        received = []

        def listen():
            connection = NetworkTool.accept_connection(listener)
            answer(connection, received)
            data = NetworkTool.receive_data(connection, 2)

            while data is not None:
                received.append(data)
                data = NetworkTool.receive_data(connection, 2)

            NetworkTool.close_connection(connection)

        work = threading.Thread(target=listen)
        work.start()
        self.addCleanup(NetworkTool.close_connection, listener)
        self.addCleanup(work.join)

        return NetworkTool.get_local_port(listener), received, work

    def test_security_false_computer(self):
        def answer(connection, received):
            received.append(NetworkTool.receive_data(connection))
            privateKey = HostPairingTool.create_private_key()
            publicKey = HostPairingTool.get_public_key(privateKey)
            NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey))
            received.append(NetworkTool.receive_data(connection))

            # it does not know the code: it tries with another one
            pairingKey = HostPairingTool.create_pairing_key(privateKey, publicKey, HostPairingTool.read_hello(received[0]), "K7QF-M2XA-9TRX")
            assert HostPairingTool.read_step(received[1], HOST_PAIRING_STEP_CENTRAL, pairingKey) is None
            NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_NEW_HOST, pairingKey, {"name": "homeAutomationEngine"}))

        port, received, work = self.start_false_host(answer)
        assert self.sender.pair_host("127.0.0.1", "K7QF-M2XA-9TRW", port) == False
        assert self.sender.hostPairingFailure == HOST_PAIRING_NO_ANSWER
        work.join()

        # the hello and the proof, and nothing after them
        assert len(received) == 2

    def test_security_computer_between_the_two(self):
        receiver = self.create_receiver()
        assert receiver.start() == True

        # it gives its own public key to each side, and transmits the rest
        def answer(connection, received):
            NetworkTool.receive_data(connection)
            publicKey = HostPairingTool.get_public_key(HostPairingTool.create_private_key())
            otherConnection = NetworkTool.open_connection("127.0.0.1", receiver.hostPairingListenedPort)
            NetworkTool.send_data(otherConnection, HostPairingTool.create_hello(publicKey))
            NetworkTool.receive_data(otherConnection)
            NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey))
            NetworkTool.send_data(otherConnection, NetworkTool.receive_data(connection))
            NetworkTool.send_data(connection, NetworkTool.receive_data(otherConnection))
            NetworkTool.close_connection(otherConnection)

        port, received, work = self.start_false_host(answer)
        assert self.sender.pair_host("127.0.0.1", receiver.hostPairingCode, port) == False
        work.join()
        assert received == []
        assert os.path.exists(self.newHostKeyPath) == False

    def test_security_data_sent_back(self):
        def answer(connection, received):
            for number in range(2):
                NetworkTool.send_data(connection, NetworkTool.receive_data(connection))

        port, received, work = self.start_false_host(answer)
        assert self.sender.pair_host("127.0.0.1", "K7QF-M2XA-9TRW", port) == False
        work.join()
        assert received == []

    def test_security_bad_values(self):
        for value in (None, 1, "", b"bad", [], {}, float("nan")):
            assert self.sender.pair_host(value, value, value) == False
            assert self.sender.pair_host("127.0.0.1", "K7QF-M2XA-9TRW", value if value is not None else "bad") == False
