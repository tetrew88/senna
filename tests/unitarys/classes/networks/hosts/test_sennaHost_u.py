"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.networks.hosts.sennaHost import *
from tests.commons.commonClassTests_u import *

class Test_sennaHost_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SennaHost

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                properties
                check methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = SennaHost

    def setUp(self):
        self.values = {"sennaHostRole": "server", "sennaHostComputerName": "raspberrypi", "hostName": "nas", "hostAddress": "192.0.2.1"}
        self.newValues = [("sennaHostRole", "client", "a\nb"), ("sennaHostComputerName", "nas", " a")]
        self.instance = SennaHost(**self.values, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Host)
        assert self.instance.classType == "SennaHost"
        assert self.instance.className == "SennaHost"
        assert self.instance.description == "testDescription"
        assert self.instance.isConform == True

    def test_creation(self):
        for name in self.values:
            assert getattr(self.instance, name) == self.values[name], name

        host = SennaHost()
        assert host.readOnly == True
        assert host.description == "instance of senna host"
        assert [getattr(host, name) for name, value, badValue in self.newValues] == ["", ""]

    def test_creation_with_bad_values(self):
        for name, value, badValue in self.newValues:
            for refusedValue in (badValue, 1, None):
                with self.assertRaisesRegex(TypeError, name):
                    SennaHost(**{name: refusedValue})
        with self.assertRaises(TypeError):
            SennaHost(hostName=1)

    def test_properties(self):
        for name, value, badValue in self.newValues:
            for newValue in (value, ""):
                version = self.instance.instanceVersion
                setattr(self.instance, name, newValue)
                assert getattr(self.instance, name) == newValue
                assert self.instance.instanceVersion == version + 1

            with self.assertRaisesRegex(TypeError, name):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == ""

        self.instance.lock()

        for name, value, badValue in self.newValues:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_check_methods(self):
        for name, value, badValue in self.newValues:
            host = SennaHost()
            assert getattr(host, f"check_{name}_conformity")() == True
            assert host.check_attributes_conformity() == True
            setattr(host, f"_{name}", badValue)
            assert getattr(host, f"check_{name}_conformity")() == False
            assert host.check_attributes_conformity() == False

        host = SennaHost()
        host._hostName = 1
        assert host.check_attributes_conformity() == False

    def test_update(self):
        for name, value, badValue in self.newValues:
            assert self.instance.update({name: value, "unknown": 1}) == True
            assert getattr(self.instance, name) == value
            with self.assertRaises(TypeError):
                self.instance.update({name: badValue})

        assert self.instance.update({"hostName": "box"}) == True
        assert self.instance.hostName == "box"
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False

        self.instance.lock()
        assert self.instance.update({"hostName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        for name in self.values:
            assert data[name] == self.values[name], name

        host = SennaHost(readOnly=False)
        assert host.from_dict(data) == True
        assert [getattr(host, name) for name in self.values] == list(self.values.values())

        for badData in (data | {"hostName": 1}, {"hostName": "refused"}, "bad"):
            assert host.from_dict(badData) == False
            assert host.hostName == "nas"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        host._hostName = 1
        assert host.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(Host, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(Host, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("hostName: nas", "sennaHostRole: server", "sennaHostComputerName: raspberrypi"):
            assert line in text

        self.instance._hostName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
