"""extra import"""
import threading
import unittest

"""core imports"""
from classes.networks.hostPairings import hostPairingSender as senderModule
from classes.networks.hostPairings.hostPairingConsole import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingConsole_f(PairingTests, unittest.TestCase):
    """
        functional testing class of the HostPairingConsole

            test scenarios:
                1. The user starts the two commands, makes a mistake in the code, then the new computer is added
    """

    def setUp(self):
        self.prepare_pairing()

    def test_functional_two_commands(self):
        newHost, central = HostPairingConsole(), HostPairingConsole()
        shown = {"newHost": [], "central": []}
        newHost.write = lambda name, *values: shown["newHost"].append((name, *values))
        central.write = lambda name, *values: shown["central"].append((name, *values))

        # the two computers of the test are the same one: the port is free, and the search is short
        receiver = self.create_receiver(hostPairingAddress="0.0.0.0", hostPairingName="kitchen")
        results = []
        work = threading.Thread(target=lambda: results.append(newHost.wait_secret_key(receiver)))
        work.start()
        assert self.wait_until(lambda: len(shown["newHost"]) == 2) == True
        code = shown["newHost"][1][1]
        answers = ["K7QF-M2XA-9TRW", code.lower().replace("-", " ")]
        central.ask = lambda name, *values: answers.pop(0)

        find_waiting_hosts = HostPairingTool.find_waiting_hosts
        self.replace(senderModule.HostPairingTool, "find_waiting_hosts", lambda duration: find_waiting_hosts(0.5))
        assert central.run(["add"], self.centralKeyPath) == 0
        work.join(20)
        assert results == [True]

        # the same fingerprint is shown on the two screens
        fingerprint = ("fingerprint", SecretKeyTool.get_secret_key_fingerprint(self.secretKey))
        assert shown["newHost"][-1] == shown["central"][-1] == fingerprint
        assert ("paired", "kitchen") in shown["central"]
