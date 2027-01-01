"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testPairings import *

class Test_hostPairing_s(PairingTests, unittest.TestCase):
    """
        security testing class of the HostPairing

            test scenarios:
                1. The name of a computer can not change what the terminal shows
                2. A locked pairing can not be modified
                3. The code and the secret key are never in the saved data, the texts or the events
    """

    def setUp(self):
        self.prepare_pairing()

    def test_security_names(self):
        for name in ("bad\nname", "bad\x1b[2Jname", "bad\u202ename", "a" * 101, " name"):
            with self.assertRaises(TypeError):
                HostPairing(hostPairingName=name)

    def test_security_locked_pairing(self):
        pairing = HostPairing(hostPairingName="homeAutomationSystem")
        assert pairing.update({"hostPairingName": "forged", "readOnly": False}) == False
        assert pairing.from_dict(HostPairing(hostPairingName="forged").to_dict()) == False
        assert pairing.hostPairingName == "homeAutomationSystem"

    def test_security_hidden_values(self):
        receiver, sender = self.create_receiver(), self.create_sender()
        assert receiver.start() == True
        code = receiver.hostPairingCode
        texts = [str(receiver), receiver.to_json(), repr(receiver)]
        assert sender.pair_host("127.0.0.1", "K7QF-M2XA-9TRW", receiver.hostPairingListenedPort) == False
        assert sender.pair_host("127.0.0.1", code, receiver.hostPairingListenedPort) == True
        assert receiver.wait(10) == True
        texts += [str(sender), sender.to_json()] + [text for event in receiver.events + sender.events for text in (str(event), event.to_json())]

        for text in texts:
            for secret in (code, code.replace("-", ""), self.secretKey):
                assert secret not in text

        # the events say nothing of the addresses and of the files
        for event in receiver.events + sender.events:
            assert "127.0.0.1" not in event.to_json()
            assert self.newHostKeyPath not in event.to_json() and self.centralKeyPath not in event.to_json()
