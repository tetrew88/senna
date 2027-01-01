"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingSender_u(PairingTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSender

            heritage:
                PairingTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation with bad values
                pair_host
                pair_host refused
                pairing already in progress
                unexpected error
                steps which fail
                answers to the secret key
    """

    coreClass = HostPairingSender

    def setUp(self):
        self.prepare_pairing()
        self.instance = HostPairingSender(hostPairingName="homeAutomationSystem", id=1, readOnly=False)
        self.sender = self.create_sender()
        self.code = HostPairingTool.create_pairing_code()

    def test_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            HostPairingSender(hostPairingName=1)

    def test_pair_host(self):
        receiver = self.create_receiver()
        assert receiver.start() == True

        # without port, hostPairingPort is used
        self.sender.hostPairingPort = receiver.hostPairingListenedPort
        code = receiver.hostPairingCode
        assert self.sender.pair_host("127.0.0.1", self.code) == False
        assert (self.sender.hostPairingFailure, self.sender.hostPairingRefusedCodesCount) == (HOST_PAIRING_CODE_REFUSED, 1)
        assert self.sender.pair_host("127.0.0.1", code) == True
        assert (self.sender.hostPairingFailure, self.sender.hostPairingRefusedCodesCount, self.sender.pairedHostName) == ("", 0, "homeAutomationEngine")
        assert self.get_events(self.sender) == [("host pairing code refused", HOST_PAIRING_CODE_REFUSED, ""), ("host paired", "", "homeAutomationEngine")]
        assert self.sender.hostPairingIsRunning == False

    def test_pair_host_refused(self):
        for attributes, address, code, port, failure in (
                ({"readOnly": True}, "127.0.0.1", self.code, 1, HOST_PAIRING_LOCKED),
                ({"hostPairingName": ""}, "127.0.0.1", self.code, 1, HOST_PAIRING_NO_NAME),
                ({"secretKeyFilePath": self.newHostKeyPath}, "127.0.0.1", self.code, 1, HOST_PAIRING_KEY_MISSING),
                ({}, "127.0.0.1", "bad", 1, HOST_PAIRING_BAD_CODE),
                ({}, "bad", self.code, 1, HOST_PAIRING_NOT_CONFORM),
                ({}, "127.0.0.1", self.code, 0, HOST_PAIRING_NOT_CONFORM),
                ({}, "127.0.0.1", self.code, self.discoveryPort, HOST_PAIRING_UNREACHABLE)):
            sender = self.create_sender(**attributes)
            assert sender.pair_host(address, code, port) == False
            assert sender.hostPairingFailure == failure
            assert self.get_events(sender) == [("failed pair host", failure, "")]

    def test_pairing_already_in_progress(self):
        with self.sender._pairingLock:
            assert self.sender.hostPairingIsRunning == True
            assert self.sender.pair_host("127.0.0.1", self.code, 1) == False
        assert self.sender.events[-1].subEvent == HOST_PAIRING_ALREADY_STARTED
        assert (self.sender.hostPairingFailure, self.sender.hostPairingIsRunning) == ("", False)

        with self.assertRaises(PermissionError):
            self.sender.hostPairingIsRunning = True

    def test_unexpected_error(self):
        with mock.patch.object(NetworkTool, "open_connection", side_effect=ValueError):
            assert self.sender.pair_host("127.0.0.1", self.code, 1) == False
        assert (self.sender.hostPairingFailure, self.sender.hostPairingIsRunning) == ("ValueError", False)

    def test_steps_which_fail(self):
        hello = HostPairingTool.create_hello(HostPairingTool.get_public_key(HostPairingTool.create_private_key()))

        # the hello is not sent, the other computer is not senna, the proof is not sent, the answer is not understood
        for sent, received in (([False], []), ([True], [b"bad"]), ([True, False], [hello]), ([True, True], [hello, b"bad"])):
            with mock.patch.object(NetworkTool, "send_data", side_effect=sent), mock.patch.object(NetworkTool, "receive_data", side_effect=received):
                assert self.sender.speak_to_new_host(mock.Mock(), self.code, self.secretKey) == {"failure": HOST_PAIRING_NO_ANSWER, "name": ""}

    def test_answers_to_the_secret_key(self):
        pairingKey = "p" * 64
        fingerprint = SecretKeyTool.get_secret_key_fingerprint(self.secretKey)

        for answer, failure in (
                (HostPairingTool.create_step(HOST_PAIRING_STEP_SAVED, pairingKey, {"fingerprint": fingerprint}), ""),
                (HostPairingTool.create_step(HOST_PAIRING_STEP_SAVED, pairingKey, {"fingerprint": "other"}), HOST_PAIRING_NOT_CONFIRMED),
                (HostPairingTool.create_step(HOST_PAIRING_STEP_NOT_SAVED, pairingKey), HOST_PAIRING_KEY_NOT_SAVED),
                (None, HOST_PAIRING_NOT_CONFIRMED)):
            with mock.patch.object(NetworkTool, "send_data", return_value=True), mock.patch.object(NetworkTool, "receive_data", return_value=answer):
                assert self.sender.send_secret_key(mock.Mock(), pairingKey, self.secretKey) == failure

        with mock.patch.object(NetworkTool, "send_data", return_value=False):
            assert self.sender.send_secret_key(mock.Mock(), pairingKey, self.secretKey) == HOST_PAIRING_NO_ANSWER
