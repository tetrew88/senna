"""extra import"""
import unittest

"""core imports"""
from classes.events.event import Event
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPaired import HostPaired
from tests.commons.testHelpers.testPairings import *

class Test_hostPairing_f(PairingTests, unittest.TestCase):
    """
        functional testing class of the HostPairing

            test scenarios:
                1. The settings are saved, and the pairing is built again from them
                2. An event of the pairing travels in json: another program can read it
    """

    def setUp(self):
        self.prepare_pairing()

    def test_functional_saved_settings(self):
        pairing = HostPairing(hostPairingName="homeAutomationSystem", hostPairingPort=6060, secretKeyFilePath=self.centralKeyPath)
        rebuilt = HostPairing.__init_from_json__(pairing.to_json())
        assert (rebuilt.hostPairingName, rebuilt.hostPairingPort) == ("homeAutomationSystem", 6060)
        assert rebuilt.get_secret_key_fingerprint() == pairing.get_secret_key_fingerprint() != ""

    def test_functional_event(self):
        sender = self.create_sender()
        assert sender.emit_host_pairing_event("paired", hostName="homeAutomationEngine") == True
        event = HostPaired.__init_from_json__(sender.events[0].to_json())
        assert (event.event, event.pairedHostName, event.targetHostPairingName) == ("host paired", "homeAutomationEngine", "homeAutomationSystem")
