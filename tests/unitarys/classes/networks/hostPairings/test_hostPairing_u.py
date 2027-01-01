"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.networks.hostPairings.hostPairing import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairing_u(PairingTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HostPairing

            heritage:
                PairingTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                creation with bad values
                attributes
                attributes of a locked class
                readOnly attributes
                conformity
                secret key methods
                events
                update
                from_dict, to_dict without the data of the mother
                str
    """

    coreClass = HostPairing

    def setUp(self):
        self.prepare_pairing()
        self.instance = HostPairing(hostPairingName="homeAutomationSystem", hostPairingPort=6060, secretKeyFilePath=self.centralKeyPath, id=1, readOnly=False)

    def test_creation(self):
        pairing = HostPairing()
        assert (pairing.hostPairingName, pairing.hostPairingPort, pairing.secretKeyFilePath) == ("", 25052, "")
        assert (pairing.hostPairingIsRunning, pairing.hostPairingRefusedCodesCount, pairing.hostPairingFailure, pairing.pairedHostName) == (False, 0, "", "")
        assert pairing.isConform == True

    def test_creation_with_bad_values(self):
        for values in ({"hostPairingName": " bad"}, {"hostPairingName": 1}, {"hostPairingPort": -1}, {"hostPairingPort": True}, {"secretKeyFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                HostPairing(**values)

    def test_attributes(self):
        for name, value, badValue in (("hostPairingName", "kitchen", "bad\nname"), ("hostPairingPort", 0, 70000), ("secretKeyFilePath", "", 1)):
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            assert self.instance.instanceVersion == version + 1

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)

            with self.assertRaises(PermissionError):
                setattr(HostPairing(), name, value)

    def test_readOnly_attributes(self):
        for name in ("hostPairingIsRunning", "hostPairingRefusedCodesCount", "hostPairingFailure", "pairedHostName"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, getattr(self.instance, name))

    def test_conformity(self):
        for name in ("_hostPairingName", "_hostPairingPort", "_secretKeyFilePath", "_id"):
            pairing = HostPairing()
            setattr(pairing, name, None)
            assert pairing.check_attributes_conformity() == False
            assert pairing.to_dict() == {}
            assert str(pairing) == NOT_CONFORM_TEXT

    def test_secret_key(self):
        assert self.instance.get_used_secret_key_file_path() == self.centralKeyPath
        assert self.instance.get_secret_key_fingerprint() == SecretKeyTool.get_secret_key_fingerprint(self.secretKey)

        with mock.patch.object(SecretKeyTool, "get_secret_key_file_path", return_value=self.newHostKeyPath):
            assert HostPairing().get_used_secret_key_file_path() == self.newHostKeyPath
            assert HostPairing().get_secret_key_fingerprint() == ""

    def test_events(self):
        events = []

        def on_event(event):
            events.append(event)
            # an event created by on_event is not given to it
            assert self.instance.emit_host_pairing_event("stopped") == False

        # by default, nothing is done
        assert self.instance.emit_host_pairing_event("started") == True

        self.instance.on_event = on_event
        for operation, eventClass in self.instance.get_event_classes().items():
            assert self.instance.emit_host_pairing_event(operation, "testSubEvent", "kitchen") == True
            assert type(events[-1]) is eventClass
            assert (events[-1].subEvent, events[-1].pairedHostName, events[-1].targetHostPairingName) == ("testSubEvent", "kitchen", "homeAutomationSystem")

        # the error of a mod never stops the pairing
        self.instance.on_event = mock.Mock(side_effect=ValueError)
        assert self.instance.emit_host_pairing_event("started") == False

    def test_update(self):
        assert self.instance.update({"hostPairingName": "kitchen", "hostPairingPort": 7070, "secretKeyFilePath": "test.key", "unknown": 1}) == True
        assert (self.instance.hostPairingName, self.instance.hostPairingPort, self.instance.secretKeyFilePath) == ("kitchen", 7070, "test.key")
        assert self.instance.update({"description": "testDescription"}) == True
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        assert HostPairing().update({"hostPairingName": "kitchen"}) == False

    def test_from_dict(self):
        data = self.instance.to_dict()
        assert self.instance.from_dict(data | {"hostPairingName": "kitchen", "hostPairingPort": "bad"}) == False
        assert self.instance.hostPairingName == "homeAutomationSystem"
        assert self.instance.from_dict("bad") == False
        assert HostPairing().from_dict(data) == False

        other = HostPairing(readOnly=False)
        assert other.from_dict(data) == True
        assert other.hostPairingName == "homeAutomationSystem"

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert other.from_dict(data | {"hostPairingName": "kitchen"}) == False
        assert other.hostPairingName == "homeAutomationSystem"

        # data which disappear during the work of the mother
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test_str(self):
        assert "hostPairingName: homeAutomationSystem" in str(self.instance)
