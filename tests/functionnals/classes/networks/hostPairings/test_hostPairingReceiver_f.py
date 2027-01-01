"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingReceiver_f(PairingTests, unittest.TestCase):
    """
        functional testing class of the HostPairingReceiver

            test scenarios:
                1. The secret key arrives, it is saved and protected, and the wait ends
                2. A wait which has failed starts again with a new code
                3. Two new computers wait at the same time: each one has its own code
    """

    def setUp(self):
        self.prepare_pairing()
        self.sender = self.create_sender()

    def test_functional_secret_key(self):
        receiver = self.create_receiver()
        assert receiver.start() == True
        assert self.sender.pair_host("127.0.0.1", receiver.hostPairingCode, receiver.hostPairingListenedPort) == True
        assert receiver.wait(10) == True

        assert SecretKeyTool.read_secret_key(self.newHostKeyPath) == self.secretKey
        assert SecretKeyTool.is_secret_key_file_protected(self.newHostKeyPath) == True
        assert receiver.get_secret_key_fingerprint() == self.sender.get_secret_key_fingerprint()
        assert receiver.pairedHostName == "homeAutomationSystem"
        assert self.get_events(receiver) == [("host pairing started", "", ""), ("host paired", "", "homeAutomationSystem"), ("host pairing stopped", "", "")]

    def test_functional_new_start(self):
        receiver = self.create_receiver()
        assert receiver.start(0.05) == True
        oldCode = receiver.hostPairingCode
        assert receiver.wait(10) == True
        assert receiver.start() == True
        assert receiver.hostPairingCode not in ("", oldCode)
        assert receiver.hostPairingFailure == ""
        assert self.sender.pair_host("127.0.0.1", receiver.hostPairingCode, receiver.hostPairingListenedPort) == True

    def test_functional_two_computers(self):
        kitchen = self.create_receiver(hostPairingName="kitchen", secretKeyFilePath=os.path.join(self.directory, "kitchen.key"))
        garage = self.create_receiver(hostPairingName="garage", secretKeyFilePath=os.path.join(self.directory, "garage.key"))
        assert (kitchen.start(), garage.start()) == (True, True)

        # the code of the other computer is refused
        assert self.sender.pair_host("127.0.0.1", garage.hostPairingCode, kitchen.hostPairingListenedPort) == False

        for receiver in (kitchen, garage):
            assert self.sender.pair_host("127.0.0.1", receiver.hostPairingCode, receiver.hostPairingListenedPort) == True
            assert self.sender.pairedHostName == receiver.hostPairingName
