"""extra import"""
import os
import tempfile

"""core imports"""
from classes.networks.hostPairings.hostPairingReceiver import *
from classes.networks.hostPairings.hostPairingSender import *
from classes.tools.networkTools import hostPairingTool as hostPairingToolModule
from tests.commons.testHelpers.testDiscoveries import *

class RecordingReceiver(HostPairingReceiver):
    """
        new computer which keeps its events
    """
    def __init__(self, *arguments, **attributes):
        HostPairingReceiver.__init__(self, *arguments, **attributes)
        self.events = []

    def on_event(self, event):
        self.events.append(event)


class RecordingSender(HostPairingSender):
    """
        central computer which keeps its events
    """
    def __init__(self, *arguments, **attributes):
        HostPairingSender.__init__(self, *arguments, **attributes)
        self.events = []

    def on_event(self, event):
        self.events.append(event)


class PairingTests(DiscoveryTests):
    """
        methods shared by the tests of the pairings: the two computers are real, but they stay inside this computer

            attributes:
                directory: temporary folder, the secret key of the user is never used
                centralKeyPath, newHostKeyPath: secret key files of the two computers
    """

    def prepare_pairing(self):
        """
            method used by the setUp for create the files and isolate the network
        """
        temporaryDirectory = tempfile.TemporaryDirectory()
        self.addCleanup(temporaryDirectory.cleanup)
        self.directory = temporaryDirectory.name
        self.centralKeyPath = os.path.join(self.directory, "central.key")
        self.newHostKeyPath = os.path.join(self.directory, "newHost.key")
        assert SecretKeyTool.save_secret_key(self.secretKey, self.centralKeyPath) == True

        self.isolate_discovery()
        self.replace(hostPairingToolModule, "NETWORK_DISCOVERY_PORT", self.discoveryPort)
        self.replace(hostPairingToolModule, "NETWORK_ANNOUNCEMENT_INTERVAL", 0.05)

    def create_receiver(self, **attributes):
        """
            method used for create a new computer, stopped at the end of the test
        """
        values = {"hostPairingName": "homeAutomationEngine", "hostPairingAddress": "127.0.0.1", "hostPairingPort": 0, "secretKeyFilePath": self.newHostKeyPath, "readOnly": False}
        receiver = RecordingReceiver(**(values | attributes))
        self.addCleanup(receiver.stop)

        return receiver

    def create_sender(self, **attributes):
        """
            method used for create a central computer
        """
        values = {"hostPairingName": "homeAutomationSystem", "secretKeyFilePath": self.centralKeyPath, "readOnly": False}

        return RecordingSender(**(values | attributes))

    def get_events(self, pairing):
        """
            method used for get the texts of the events of a pairing (return: list of tuple)
        """
        return [(event.event, event.subEvent, event.pairedHostName) for event in pairing.events]
