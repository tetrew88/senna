"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.networks.hostPairings import hostPairingReceiver as receiverModule
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingReceiver_u(PairingTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HostPairingReceiver

            heritage:
                PairingTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation with bad values
                attributes
                readOnly attributes
                conformity
                update and from_dict
                start and stop
                start refused
                start without thread available
                stop refused
                stop called by on_event
                pairing in progress which is too long
                end of the duration
                announcement
                bad connections
                answer never sent
                unexpected error
                secret key not saved
    """

    coreClass = HostPairingReceiver

    def setUp(self):
        self.prepare_pairing()
        self.replace(receiverModule, "HOST_PAIRING_LISTEN_INTERVAL", 0.02)
        self.replace(receiverModule, "HOST_PAIRING_TIMEOUT", 1.0)
        self.instance = HostPairingReceiver(hostPairingAddress="127.0.0.1", hostPairingName="homeAutomationEngine", id=1, readOnly=False)
        self.receiver = self.create_receiver()

    def connect(self):
        connection = NetworkTool.open_connection("127.0.0.1", self.receiver.hostPairingListenedPort)
        self.addCleanup(NetworkTool.close_connection, connection)

        return connection

    def prove_code(self, content: dict):
        """
            method used for do the first steps of a central computer (return: tuple (connection, key of the pairing))
        """
        connection = self.connect()
        privateKey = HostPairingTool.create_private_key()
        publicKey = HostPairingTool.get_public_key(privateKey)
        NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey))
        newHostKey = HostPairingTool.read_hello(NetworkTool.receive_data(connection))
        pairingKey = HostPairingTool.create_pairing_key(privateKey, newHostKey, publicKey, self.receiver.hostPairingCode)
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_CENTRAL, pairingKey, content))

        return connection, pairingKey

    def test_creation_with_bad_values(self):
        for values in ({"hostPairingAddress": "bad"}, {"hostPairingName": 1}):
            with self.assertRaises(TypeError):
                HostPairingReceiver(**values)

    def test_attributes(self):
        self.instance.hostPairingAddress = "0.0.0.0"
        assert self.instance.hostPairingAddress == "0.0.0.0"
        with self.assertRaises(TypeError):
            self.instance.hostPairingAddress = "bad"
        with self.assertRaises(PermissionError):
            HostPairingReceiver().hostPairingAddress = "127.0.0.1"

    def test_readOnly_attributes(self):
        for name in ("hostPairingIsRunning", "hostPairingCode", "hostPairingListenedPort"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, getattr(self.instance, name))

    def test_conformity(self):
        for name in ("_hostPairingAddress", "_hostPairingName"):
            receiver = HostPairingReceiver()
            setattr(receiver, name, None)
            assert receiver.check_attributes_conformity() == False
            assert receiver.to_dict() == {}

    def test_update_and_from_dict(self):
        assert self.instance.update({"hostPairingAddress": "0.0.0.0", "hostPairingName": "kitchen", "unknown": 1}) == True
        assert (self.instance.hostPairingAddress, self.instance.hostPairingName) == ("0.0.0.0", "kitchen")
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        assert HostPairingReceiver().update({"hostPairingAddress": "0.0.0.0"}) == False

        data = self.instance.to_dict()
        assert self.instance.from_dict(data | {"hostPairingAddress": "127.0.0.1", "hostPairingPort": "bad"}) == False
        assert self.instance.from_dict(data | {"hostPairingAddress": "bad"}) == False
        assert self.instance.hostPairingAddress == "0.0.0.0"
        assert self.instance.from_dict("bad") == False
        assert HostPairingReceiver().from_dict(data) == False
        assert self.instance.from_dict(data | {"hostPairingAddress": "127.0.0.1"}) == True
        assert self.instance.hostPairingAddress == "127.0.0.1"

        with mock.patch.object(HostPairing, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test_start_and_stop(self):
        assert self.receiver.wait() == True
        assert self.receiver.start() == True
        assert HostPairingTool.check_pairing_code_conformity(self.receiver.hostPairingCode) == True
        assert self.receiver.hostPairingIsRunning == True
        assert self.receiver.hostPairingListenedPort > 0
        assert self.receiver.wait(0.05) == False
        assert self.receiver.wait("bad") == False

        assert self.receiver.stop() == True
        assert (self.receiver.hostPairingCode, self.receiver.hostPairingIsRunning, self.receiver.hostPairingListenedPort) == ("", False, -1)
        assert self.get_events(self.receiver) == [("host pairing started", "", ""), ("host pairing stopped", "", "")]
        assert self.receiver.events[-1].targetHostPairingIsRunning == False

    def test_start_refused(self):
        assert self.receiver.start() == True
        assert self.receiver.start() == False
        assert self.receiver.events[-1].subEvent == HOST_PAIRING_ALREADY_STARTED
        assert self.receiver.hostPairingFailure == ""

        for attributes, duration, failure in (
                ({"readOnly": True}, 10, HOST_PAIRING_LOCKED),
                ({"hostPairingName": ""}, 10, HOST_PAIRING_NO_NAME),
                ({}, 0, HOST_PAIRING_NOT_CONFORM),
                ({"secretKeyFilePath": self.centralKeyPath}, 10, HOST_PAIRING_KEY_EXISTS),
                ({"hostPairingPort": self.receiver.hostPairingListenedPort}, 10, HOST_PAIRING_PORT_NOT_OPENED)):
            receiver = self.create_receiver(**attributes)
            assert receiver.start(duration) == False
            assert receiver.hostPairingFailure == failure
            assert self.get_events(receiver) == [("failed start host pairing", failure, "")]

    def test_start_without_thread(self):
        with mock.patch.object(receiverModule.threading.Thread, "start", side_effect=RuntimeError):
            assert self.receiver.start() == False
        assert (self.receiver.hostPairingFailure, self.receiver.hostPairingCode) == ("RuntimeError", "")
        assert self.receiver.start() == True

    def test_stop_refused(self):
        assert self.receiver.stop() == False
        assert self.receiver.start() == True
        assert self.receiver.stop("bad") == False
        assert self.receiver.hostPairingIsRunning == True

    def test_stop_called_by_on_event(self):
        results = []

        def on_event(event):
            if event.event == "failed pair host":
                results.append((self.receiver.stop(), self.receiver.wait()))

        self.receiver.on_event = on_event
        assert self.receiver.start() == True
        NetworkTool.close_connection(self.connect())
        assert self.receiver.wait(10) == True

        # the stop is accepted, the pairing ends just after on_event
        assert results == [(True, False)]

    def test_stop_too_long(self):
        assert self.receiver.start() == True
        connection = self.connect()
        self.wait_until(lambda: False, 0.1)
        assert self.receiver.stop(0.05) == False
        assert self.receiver.events[-1].event == "failed stop host pairing"
        NetworkTool.close_connection(connection)
        assert self.receiver.wait(10) == True

    def test_end_of_the_duration(self):
        assert self.receiver.start(0.05) == True
        assert self.receiver.wait(10) == True
        assert (self.receiver.hostPairingFailure, self.receiver.hostPairingCode) == (HOST_PAIRING_TOO_LONG, "")
        assert self.get_events(self.receiver)[-1] == ("host pairing stopped", HOST_PAIRING_TOO_LONG, "")

    def test_announcement(self):
        receiver = self.create_receiver(hostPairingAddress="0.0.0.0")
        assert receiver.start() == True
        hosts = HostPairingSender.find_waiting_hosts(0.5)
        assert [(host.hostName, host.hostPort) for host in hosts] == [("homeAutomationEngine", receiver.hostPairingListenedPort)]

        # 127.0.0.1: nobody can connect from the network, it is not announced
        assert receiver.stop() == True
        assert self.receiver.start() == True
        assert HostPairingSender.find_waiting_hosts(0.2) == []

    def test_bad_connections(self):
        assert self.receiver.start() == True

        # a data which is not a hello, a computer which leaves after the hello, a name which is not conform, a step which is not the awaited one
        NetworkTool.send_data(self.connect(), b"bad")
        connection = self.connect()
        NetworkTool.send_data(connection, HostPairingTool.create_hello(HostPairingTool.get_public_key(HostPairingTool.create_private_key())))
        assert HostPairingTool.read_hello(NetworkTool.receive_data(connection)) != b""
        NetworkTool.close_connection(connection)
        self.prove_code({"name": "bad\nname"})
        connection, pairingKey = self.prove_code({"name": "central"})
        NetworkTool.send_data(connection, HostPairingTool.create_step("other", pairingKey))

        assert self.wait_until(lambda: len(self.receiver.events) == 5) == True
        assert self.get_events(self.receiver)[1:] == [("failed pair host", HOST_PAIRING_NO_ANSWER, "")] * 4

        # a bad connection is not a bad code, and the wait continues
        assert (self.receiver.hostPairingRefusedCodesCount, self.receiver.hostPairingIsRunning) == (0, True)

    def test_answer_never_sent(self):
        assert self.receiver.start() == True

        for sentCount in (0, 1):
            results = [True] * sentCount + [False]
            connection = mock.Mock()
            hello = HostPairingTool.create_hello(HostPairingTool.get_public_key(HostPairingTool.create_private_key()))
            with (mock.patch.object(NetworkTool, "receive_data", side_effect=[hello, b"proof"]),
                  mock.patch.object(NetworkTool, "send_data", side_effect=results),
                  mock.patch.object(HostPairingTool, "read_step", return_value={"name": "central"})):
                assert self.receiver.answer_central(connection) == HOST_PAIRING_NO_ANSWER

    def test_unexpected_error(self):
        self.receiver.answer_central = mock.Mock(side_effect=ValueError)
        assert self.receiver.start() == True
        self.connect()
        assert self.wait_until(lambda: len(self.receiver.events) == 2) == True
        assert self.get_events(self.receiver)[-1] == ("failed pair host", "ValueError", "")
        assert self.receiver.hostPairingIsRunning == True

    def test_secret_key_not_saved(self):
        assert self.receiver.start() == True
        connection, pairingKey = self.prove_code({"name": "central"})
        assert HostPairingTool.read_step(NetworkTool.receive_data(connection), HOST_PAIRING_STEP_NEW_HOST, pairingKey) == {"name": "homeAutomationEngine"}
        NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_SECRET_KEY, pairingKey, {"secretKey": "too short"}))
        assert HostPairingTool.read_step(NetworkTool.receive_data(connection), HOST_PAIRING_STEP_NOT_SAVED, pairingKey) == {}
        assert self.wait_until(lambda: len(self.receiver.events) == 2) == True
        assert self.receiver.events[-1].subEvent == HOST_PAIRING_KEY_NOT_SAVED
        assert (os.path.exists(self.newHostKeyPath), self.receiver.pairedHostName) == (False, "")
