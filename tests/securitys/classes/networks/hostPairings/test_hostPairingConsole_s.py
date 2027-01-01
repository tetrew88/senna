"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.networks.hostPairings.hostPairingConsole import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingConsole_s(PairingTests, unittest.TestCase):
    """
        security testing class of the HostPairingConsole

            test scenarios:
                1. A code written in the command is refused: the commands stay in the history of the terminal
                2. Ctrl + C: the code shown before does not work anymore
                3. The secret key is never shown
    """

    def setUp(self):
        self.prepare_pairing()
        self.console = HostPairingConsole()

    def test_security_code_written_in_the_command(self):
        with mock.patch("builtins.print") as show:
            assert self.console.run(["add", "K7QF-M2XA-9TRW"], self.centralKeyPath) == 1
        show.assert_called_once_with(HOST_PAIRING_CONSOLE_TEXTS["help"])

    def test_security_stopped_wait(self):
        receiver = self.create_receiver()
        receiver.wait = mock.Mock(side_effect=[KeyboardInterrupt, True])
        with mock.patch("builtins.print"), self.assertRaises(KeyboardInterrupt):
            self.console.wait_secret_key(receiver)
        assert self.wait_until(lambda: receiver.hostPairingCode == "") == True

    def test_security_secret_key_never_shown(self):
        receiver = self.create_receiver()

        # the secret key arrives during the wait
        receiver.wait = lambda *values: self.create_sender().pair_host("127.0.0.1", receiver.hostPairingCode, receiver.hostPairingListenedPort)
        with mock.patch("builtins.print") as show:
            assert self.console.wait_secret_key(receiver) == True
        assert self.secretKey not in str(show.call_args_list)
