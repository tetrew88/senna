"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.networks.hosts.host import *
from tests.commons.commonClassTests_u import *

class Test_host_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Host

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                readOnly properties
                check methods
                response methods
                response methods of a locked class
                host without datetime
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Host

    def setUp(self):
        self.responseDatetime = datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)
        self.values = {"hostName": "nas", "hostAddress": "nas.local", "hostPort": 445, "hostState": "reachable", "hostConnectionState": "connected", "hostResponseTime": 0.25, "hostLastResponseDatetime": self.responseDatetime}
        self.instance = Host(**self.values, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "Host"
        assert self.instance.className == "Host"
        assert self.instance.isConform == True

    def test_creation(self):
        for name in self.values:
            assert getattr(self.instance, name) == self.values[name], name
        assert self.instance.hostLastResponseDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"

        host = Host()
        assert host.readOnly == True
        assert [getattr(host, name) for name in self.values] == ["", "", -1, "unknown", "", -1.0, None]
        assert host.hostLastResponseDatetimeIsoFormat == ""
        assert type(Host(hostResponseTime=1).hostResponseTime) == float

    def test_creation_with_bad_values(self):
        for name, value in [("hostName", "a\nb"), ("hostAddress", "a b"), ("hostPort", 0), ("hostState", "bad"), ("hostState", ["reachable"]), ("hostConnectionState", 1), ("hostResponseTime", -2), ("hostLastResponseDatetime", "2026-01-01")]:
            with self.assertRaisesRegex(TypeError, name):
                Host(**{name: value})
        with self.assertRaises(TypeError):
            Host(id="bad")

    def test_static_methods(self):
        for name in ("nas", "cuisine été", "a" * 100):
            assert Host.check_name_conformity(name) == True, name
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert Host.check_name_conformity(name) == False, name

        for responseTime in (0, 0.5, 60, -1, -1.0):
            assert Host.check_response_time_conformity(responseTime) == True, responseTime
        for responseTime in (-0.5, -2, True, "1", None, float("nan"), float("inf")):
            assert Host.check_response_time_conformity(responseTime) == False, responseTime

        assert Host.get_hidden_attributes_names() == ["hostAddress"]

        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert Host.convert_host_datetime(None) is None
        assert Host.convert_host_datetime(localDatetime) == localDatetime.astimezone(timezone.utc)
        with self.assertRaises(ValueError):
            Host.convert_host_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2))))

    def test_properties(self):
        newValues = [
            ("hostName", "box", "a\nb"),
            ("hostAddress", "::1", "a b"),
            ("hostPort", 80, 65536),
            ("hostState", "slow", "bad"),
            ("hostConnectionState", "refused", 1),
            ("hostResponseTime", 1.5, "bad"),
            ("hostLastResponseDatetime", self.responseDatetime + timedelta(hours=1), "bad")
        ]

        for name, value, badValue in newValues:
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            assert self.instance.instanceVersion == version + 1

            with self.assertRaisesRegex(TypeError, name):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        for name, value in (("hostName", ""), ("hostAddress", ""), ("hostPort", -1), ("hostResponseTime", -1.0), ("hostLastResponseDatetime", None)):
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

        self.instance.lock()

        for name, value, badValue in newValues:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        with self.assertRaises(PermissionError):
            self.instance.hostLastResponseDatetimeIsoFormat = ""

    def test_check_methods(self):
        for name, badValue in [("hostName", 1), ("hostAddress", "a b"), ("hostPort", 0), ("hostState", "bad"), ("hostConnectionState", 1), ("hostResponseTime", 1), ("hostResponseTime", -5.0), ("hostLastResponseDatetime", "bad")]:
            host = Host()
            assert getattr(host, f"check_{name}_conformity")() == True
            assert host.check_attributes_conformity() == True
            setattr(host, f"_{name}", badValue)
            assert getattr(host, f"check_{name}_conformity")() == False
            assert host.check_attributes_conformity() == False

        host = Host()
        host._id = "bad"
        assert host.check_attributes_conformity() == False

    def test_response_methods(self):
        host = Host(hostName="nas", readOnly=False)
        start = datetime.now(timezone.utc)

        assert host.set_response("connected", 0.02) == True
        assert (host.hostConnectionState, host.hostResponseTime) == ("connected", 0.02)
        assert start <= host.hostLastResponseDatetime <= datetime.now(timezone.utc)
        lastResponse = host.hostLastResponseDatetime

        # the datetime of the last answer stays
        assert host.set_no_response("timeout") == True
        assert (host.hostConnectionState, host.hostResponseTime, host.hostLastResponseDatetime) == ("timeout", -1.0, lastResponse)

        assert host.set_response("refused") == True
        assert (host.hostConnectionState, host.hostResponseTime) == ("refused", -1.0)

        assert host.set_response(1) == False
        assert host.set_response("connected", "bad") == False
        assert host.set_no_response(1) == False
        assert host.hostConnectionState == "refused"

        # the state is decided by the monitor
        assert host.hostState == "unknown"

    def test_response_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()
        assert self.instance.set_response("connected", 1.0) == False
        assert self.instance.set_no_response("timeout") == False
        assert self.instance.to_dict() == data

    def test_host_without_datetime(self):
        host = Host(hostName="nas")
        rebuilt = Host.__init_from_json__(host.to_json())
        assert rebuilt == host
        assert rebuilt.hostLastResponseDatetime is None

        with self.assertRaises(TypeError):
            Host.__init_from_dict__(host.to_dict() | {"hostLastResponseDatetimeIsoFormat": None})
        with self.assertRaises(ValueError):
            Host.__init_from_dict__(host.to_dict() | {"hostLastResponseDatetimeIsoFormat": "bad"})

    def test_update(self):
        values = {"hostName": "box", "hostAddress": "192.0.2.1", "hostPort": 80, "hostState": "unreachable", "hostConnectionState": "timeout", "hostResponseTime": -1.0, "hostLastResponseDatetime": None, "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.instance, name) == values[name], name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"hostPort": "bad"})

        self.instance.lock()
        assert self.instance.update({"hostName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        for name in self.values:
            if name != "hostLastResponseDatetime":
                assert data[name] == self.values[name], name
        assert data["hostLastResponseDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"

        host = Host(readOnly=False)
        assert host.from_dict(data) == True
        assert (host.hostName, host.hostPort, host.hostLastResponseDatetime) == ("nas", 445, self.responseDatetime)

        for badData in (data | {"hostLastResponseDatetimeIsoFormat": "bad", "hostName": "refused"}, {"hostName": "refused"}, "bad"):
            assert host.from_dict(badData) == False
            assert host.hostName == "nas"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        host._hostName = 1
        assert host.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("hostName: nas", "hostPort: 445", "hostState: reachable", "hostConnectionState: connected", "hostResponseTime: 0.25", "hostLastResponseDatetimeIsoFormat: 2026-01-01T08:00:00+00:00"):
            assert line in text

        self.instance._hostName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
