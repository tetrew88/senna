"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingReceiver_s(PairingTests, unittest.TestCase):
    """
        security testing class of the HostPairingReceiver

            test scenarios:
                1. After 5 bad codes, the computer stops to wait and the good code does not work anymore
                2. The code works only one time
                3. An existing secret key is never replaced, even if it appears during the wait
                4. A stranger without the code can not give a false secret key, even if he sends it without waiting
                5. The proof of the new computer is never given to a stranger
                6. Damaged data never stop the wait
                7. A copied pairing sent again is refused
    """

    def setUp(self):
        self.prepare_pairing()
        self.receiver = self.create_receiver()
        self.sender = self.create_sender()

    def start(self):
        assert self.receiver.start() == True
        self.port = self.receiver.hostPairingListenedPort
        self.code = self.receiver.hostPairingCode

    def test_security_too_many_codes(self):
        self.start()
        for number in range(MAX_REFUSED_PAIRING_CODES):
            assert self.sender.pair_host("127.0.0.1", HostPairingTool.create_pairing_code(), self.port) == False
            assert self.sender.hostPairingFailure == HOST_PAIRING_CODE_REFUSED

        assert self.receiver.wait(10) == True
        assert self.receiver.hostPairingFailure == HOST_PAIRING_TOO_MANY_CODES
        assert self.sender.pair_host("127.0.0.1", self.code, self.port) == False
        assert os.path.exists(self.newHostKeyPath) == False

    def test_security_code_used_one_time(self):
        self.start()
        assert self.sender.pair_host("127.0.0.1", self.code, self.port) == True
        assert self.receiver.wait(10) == True
        assert self.sender.pair_host("127.0.0.1", self.code, self.port) == False

        # a new start is refused too: the computer has its key
        assert self.receiver.start() == False
        assert self.receiver.hostPairingFailure == HOST_PAIRING_KEY_EXISTS

    def test_security_existing_key(self):
        self.start()
        otherKey = SecretKeyTool.create_secret_key()
        assert SecretKeyTool.save_secret_key(otherKey, self.newHostKeyPath) == True
        assert self.sender.pair_host("127.0.0.1", self.code, self.port) == False
        assert self.sender.hostPairingFailure == HOST_PAIRING_KEY_NOT_SAVED
        assert SecretKeyTool.read_secret_key(self.newHostKeyPath) == otherKey

    def test_security_stranger(self):
        self.start()
        connection = NetworkTool.open_connection("127.0.0.1", self.port)
        self.addCleanup(NetworkTool.close_connection, connection)
        privateKey = HostPairingTool.create_private_key()
        publicKey = HostPairingTool.get_public_key(privateKey)
        NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey))
        newHostKey = HostPairingTool.read_hello(NetworkTool.receive_data(connection))

        # he only knows the public keys: his key is not the one of the new computer
        pairingKey = HostPairingTool.create_pairing_key(privateKey, newHostKey, publicKey, "K7QF-M2XA-9TRW")
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_CENTRAL, pairingKey, {"name": "stranger"}))

        # no proof, no name: only the refusal, then the end of the connection
        # (the false key is sent after it: a connection closed with a data not read can lose the refusal on Windows)
        assert NetworkTool.receive_data(connection) == HOST_PAIRING_REFUSED_ANSWER
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_SECRET_KEY, pairingKey, {"secretKey": "s" * 64}))
        assert NetworkTool.receive_data(connection) is None
        assert self.wait_until(lambda: self.receiver.hostPairingRefusedCodesCount == 1) == True
        assert os.path.exists(self.newHostKeyPath) == False

    def test_security_stranger_who_does_not_wait(self):
        self.start()
        connection = NetworkTool.open_connection("127.0.0.1", self.port)
        self.addCleanup(NetworkTool.close_connection, connection)
        privateKey = HostPairingTool.create_private_key()
        publicKey = HostPairingTool.get_public_key(privateKey)
        pairingKey = HostPairingTool.create_pairing_key(privateKey, HostPairingTool.get_public_key(HostPairingTool.create_private_key()), publicKey, "K7QF-M2XA-9TRW")

        # the false key is sent without waiting for the answers: it is never read
        NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey))
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_CENTRAL, pairingKey, {"name": "stranger"}))
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_SECRET_KEY, pairingKey, {"secretKey": "s" * 64}))
        assert self.wait_until(lambda: self.receiver.hostPairingRefusedCodesCount == 1) == True
        assert os.path.exists(self.newHostKeyPath) == False
        assert self.receiver.hostPairingIsRunning == True

    def test_security_damaged_data(self):
        self.start()
        for data in (b"", b"\xff" * 100, b"{}", b"[" * 5000, b'{"type": "sennaPairingHello1", "publicKey": 1}', HostPairingTool.create_hello(bytes(32))):
            connection = NetworkTool.open_connection("127.0.0.1", self.port)
            NetworkTool.send_data(connection, data)
            NetworkTool.close_connection(connection)

        # the good central computer still succeeds
        assert self.sender.pair_host("127.0.0.1", self.code, self.port) == True

    def test_security_copied_pairing(self):
        self.start()
        sentData = []
        send_data = NetworkTool.send_data

        # the spy copies all the data of the two computers, and the new computer can not save the key the first time
        def spy(connection, data, *values):
            sentData.append(data)
            return send_data(connection, data, *values)

        with mock.patch.object(NetworkTool, "send_data", spy), mock.patch.object(SecretKeyTool, "save_secret_key", return_value=False):
            assert self.sender.pair_host("127.0.0.1", self.code, self.port) == False
        assert all(self.secretKey.encode() not in data and self.code.encode() not in data for data in sentData)

        connection = NetworkTool.open_connection("127.0.0.1", self.port)
        self.addCleanup(NetworkTool.close_connection, connection)
        for data in sentData:
            NetworkTool.send_data(connection, data)
        assert self.wait_until(lambda: self.receiver.hostPairingRefusedCodesCount == 1) == True
        assert os.path.exists(self.newHostKeyPath) == False
