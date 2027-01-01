"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.networks.hostPairings import hostPairingConsole as consoleModule
from classes.networks.hostPairings.hostPairingConsole import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingConsole_u(PairingTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HostPairingConsole

            heritage:
                PairingTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation with bad values
                run
                name of the computer
                ask and write
                explanations of the failures
                secret key of the central computer
                choice of the new computer
                tries of the code
                wait which fails
                add stopped by the user
    """

    coreClass = HostPairingConsole

    def setUp(self):
        self.prepare_pairing()
        self.instance = HostPairingConsole()
        self.console = HostPairingConsole()
        self.written = []
        self.answers = []
        self.console.write = lambda name, *values: self.written.append(name)
        self.console.ask = lambda name, *values: self.answers.pop(0)
        self.sender = self.create_sender()

    def test_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            HostPairingConsole(id="bad")

    def test_run(self):
        for arguments in ([], ["bad"], ["wait", "K7QF-M2XA-9TRW"]):
            assert self.console.run(arguments) == 1
        assert self.written == ["help"] * 3

        for command, method in (("wait", "wait_secret_key"), ("add", "add_host")):
            with mock.patch.object(self.console, method, return_value=True) as work:
                assert self.console.run([command], self.newHostKeyPath) == 0
            assert work.call_args[0][0].secretKeyFilePath == self.newHostKeyPath

            # Ctrl + C
            with mock.patch.object(self.console, method, side_effect=KeyboardInterrupt):
                assert self.console.run([command], self.newHostKeyPath) == 1
            assert self.written[-1] == "stopped"

    def test_computer_name(self):
        for name, result in (("raspberrypi", "raspberrypi"), ("", "senna")):
            with mock.patch.object(consoleModule.socket, "gethostname", return_value=name):
                assert self.instance.get_computer_name() == result

    def test_ask_and_write(self):
        with mock.patch("builtins.input", return_value="K7QF") as ask:
            assert self.instance.ask("code", "kitchen") == "K7QF"
        ask.assert_called_once_with("Code affiché sur kitchen (vide pour arrêter) : ")

        with mock.patch("builtins.print") as show:
            self.instance.write("paired", "kitchen")
        show.assert_called_once_with("C'est fait : kitchen est relié.")

    def test_write_failure(self):
        with mock.patch("builtins.print") as show:
            self.instance.write_failure(HOST_PAIRING_CODE_REFUSED)
            self.instance.write_failure("ValueError")
        assert [call[0][0] for call in show.call_args_list] == ["L'ajout a échoué : le code n'est pas le bon.", "L'ajout a échoué : ValueError"]

    def test_prepare_secret_key(self):
        assert self.console.prepare_secret_key(self.sender) == True

        sender = self.create_sender(secretKeyFilePath=self.newHostKeyPath)
        self.answers = ["n", "o", "oui"]
        assert self.console.prepare_secret_key(sender) == False
        assert os.path.exists(self.newHostKeyPath) == False

        with mock.patch.object(SecretKeyTool, "save_secret_key", return_value=False):
            assert self.console.prepare_secret_key(sender) == False

        assert self.console.prepare_secret_key(sender) == True
        assert SecretKeyTool.read_secret_key(self.newHostKeyPath) != ""

        # a file which can not be read is never replaced
        with open(self.newHostKeyPath, "w") as file:
            file.write("bad")
        assert self.console.prepare_secret_key(sender) == False
        assert self.written == ["stopped", "unreadableKey", "unreadableKey"]

    def test_choose_host(self):
        hosts = [HostPairingTool.read_waiting_announcement(HostPairingTool.create_waiting_announcement(name, 25052), address) for name, address in (("garage", "192.0.2.1"), ("kitchen", "192.0.2.2"))]
        kitchen = {"name": "kitchen", "address": "192.0.2.2", "port": 25052}

        for foundHosts, answers, result in (
                (hosts[1:], [], kitchen),
                (hosts, ["2"], kitchen),
                (hosts, ["0"], None),
                (hosts, [""], None),
                ([], ["192.0.2.9"], {"name": "192.0.2.9", "address": "192.0.2.9", "port": None}),
                ([], [""], None)):
            self.answers = list(answers)
            with mock.patch.object(HostPairingSender, "find_waiting_hosts", return_value=foundHosts):
                assert self.console.choose_host(self.sender) == result

    def test_try_codes(self):
        host = {"name": "kitchen", "address": "192.0.2.2", "port": 25052}
        code = "K7QF-M2XA-9TRW"

        def pair_host(failures):
            def pair(*values):
                self.sender._hostPairingFailure = failures.pop(0)
                return self.sender.hostPairingFailure == ""
            return pair

        for answers, failures, result, written in (
                ([code], [""], True, []),
                (["bad", code, code], [HOST_PAIRING_CODE_REFUSED, ""], True, ["badCode", "failed"]),
                ([code] * 3, [HOST_PAIRING_CODE_REFUSED] * 3, False, ["failed"] * 3),
                ([code], [HOST_PAIRING_UNREACHABLE], False, ["failed"]),
                ([" "], [], False, ["stopped"])):
            self.answers, self.written = list(answers), []
            self.sender.pair_host = pair_host(failures)
            assert self.console.try_codes(self.sender, host) == result
            assert self.written == written

    def test_wait_which_fails(self):
        receiver = self.create_receiver(secretKeyFilePath=self.centralKeyPath)
        assert self.console.wait_secret_key(receiver) == False
        assert self.written == ["failed"]

    def test_add_stopped(self):
        self.console.choose_host = lambda sender: None
        assert self.console.add_host(self.sender) == False
        assert self.written == ["stopped"]

        self.console.prepare_secret_key = lambda sender: False
        assert self.console.add_host(self.sender) == False
