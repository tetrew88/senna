"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.networks.serverClient import *
from tests.commons.commonClassTests_u import *

class Test_serverClient_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ServerClient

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
                connection methods
                connection methods of a locked class
                client without datetime
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = ServerClient

    def setUp(self):
        self.connectionDatetime = datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)
        self.messageDatetime = datetime(2026, 1, 1, 9, 0, tzinfo=timezone.utc)
        self.instance = ServerClient(serverClientName="kitchen", serverClientAddress="192.0.2.1", serverClientIsConnected=True, serverClientLastConnectionDatetime=self.connectionDatetime, serverClientLastMessageDatetime=self.messageDatetime, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "ServerClient"
        assert self.instance.className == "ServerClient"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.serverClientName, self.instance.serverClientAddress, self.instance.serverClientIsConnected) == ("kitchen", "192.0.2.1", True)
        assert self.instance.serverClientLastConnectionDatetime == self.connectionDatetime
        assert self.instance.serverClientLastConnectionDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.instance.serverClientLastMessageDatetime == self.messageDatetime
        assert self.instance.serverClientLastMessageDatetimeIsoFormat == "2026-01-01T09:00:00+00:00"

        client = ServerClient()
        assert client.readOnly == True
        assert (client.serverClientName, client.serverClientAddress, client.serverClientIsConnected) == ("", "", False)
        assert (client.serverClientLastConnectionDatetime, client.serverClientLastMessageDatetime) == (None, None)
        assert (client.serverClientLastConnectionDatetimeIsoFormat, client.serverClientLastMessageDatetimeIsoFormat) == ("", "")

    def test_creation_with_bad_values(self):
        for values in ({"serverClientName": 1}, {"serverClientName": "a\nb"}, {"serverClientAddress": "localhost"}, {"serverClientIsConnected": 1}, {"serverClientLastConnectionDatetime": "2026-01-01"}, {"serverClientLastMessageDatetime": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                ServerClient(**values)

    def test_static_methods(self):
        assert ServerClient.check_name_conformity("cuisine-été") == True
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert ServerClient.check_name_conformity(name) == False, name

        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert ServerClient.convert_client_datetime(None, "test") is None
        assert ServerClient.convert_client_datetime(localDatetime, "test") == localDatetime.astimezone(timezone.utc)
        assert ServerClient.convert_client_datetime(localDatetime, "test").tzinfo is timezone.utc

        with self.assertRaises(ValueError):
            ServerClient.convert_client_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2))), "test")

    def test_properties(self):
        values = [
            ("serverClientName", "garage", "a\nb"),
            ("serverClientAddress", "::1", "localhost"),
            ("serverClientIsConnected", False, 1),
            ("serverClientLastConnectionDatetime", self.messageDatetime, "bad"),
            ("serverClientLastMessageDatetime", self.connectionDatetime, "bad")
        ]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 6

        for name, value in (("serverClientName", ""), ("serverClientAddress", ""), ("serverClientLastConnectionDatetime", None), ("serverClientLastMessageDatetime", None)):
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

        self.instance.lock()

        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        for name in ("serverClientLastConnectionDatetimeIsoFormat", "serverClientLastMessageDatetimeIsoFormat"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "")

    def test_check_methods(self):
        for name, badValue in [("serverClientName", 1), ("serverClientAddress", "bad"), ("serverClientIsConnected", 1), ("serverClientLastConnectionDatetime", "bad"), ("serverClientLastMessageDatetime", "bad")]:
            client = ServerClient()
            assert getattr(client, f"check_{name}_conformity")() == True
            setattr(client, f"_{name}", badValue)
            assert getattr(client, f"check_{name}_conformity")() == False
            assert client.check_attributes_conformity() == False

        client = ServerClient()
        client._id = "bad"
        assert client.check_attributes_conformity() == False

    def test_connection_methods(self):
        client = ServerClient(serverClientName="kitchen", readOnly=False)
        start = datetime.now(timezone.utc)

        assert client.set_connected("192.0.2.7") == True
        assert (client.serverClientIsConnected, client.serverClientAddress) == (True, "192.0.2.7")
        assert start <= client.serverClientLastConnectionDatetime <= datetime.now(timezone.utc)
        assert client.serverClientLastMessageDatetime is None

        assert client.set_message_received() == True
        assert client.serverClientLastConnectionDatetime <= client.serverClientLastMessageDatetime <= datetime.now(timezone.utc)

        # the last informations stay after the disconnection
        assert client.set_disconnected() == True
        assert (client.serverClientIsConnected, client.serverClientAddress) == (False, "192.0.2.7")
        assert client.serverClientLastConnectionDatetime is not None

        assert client.set_connected("bad address") == False
        assert (client.serverClientIsConnected, client.serverClientAddress) == (False, "192.0.2.7")

        # address unknown
        assert client.set_connected() == True
        assert (client.serverClientIsConnected, client.serverClientAddress) == (True, "")

    def test_connection_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()

        assert self.instance.set_connected("192.0.2.7") == False
        assert self.instance.set_disconnected() == False
        assert self.instance.set_message_received() == False
        assert self.instance.to_dict() == data

    def test_client_without_datetime(self):
        client = ServerClient(serverClientName="kitchen")
        rebuilt = ServerClient.__init_from_json__(client.to_json())
        assert rebuilt == client
        assert (rebuilt.serverClientLastConnectionDatetime, rebuilt.serverClientLastMessageDatetime) == (None, None)

        with self.assertRaises(TypeError):
            ServerClient.__init_from_dict__(client.to_dict() | {"serverClientLastMessageDatetimeIsoFormat": None})
        with self.assertRaises(ValueError):
            ServerClient.__init_from_dict__(client.to_dict() | {"serverClientLastMessageDatetimeIsoFormat": "bad"})

    def test_update(self):
        values = {"serverClientName": "garage", "serverClientAddress": "::1", "serverClientIsConnected": False, "serverClientLastConnectionDatetime": None, "serverClientLastMessageDatetime": self.connectionDatetime, "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.instance, name) == values[name], name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"serverClientAddress": "bad"})

        self.instance.lock()
        assert self.instance.update({"serverClientName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["serverClientName"], data["serverClientAddress"], data["serverClientIsConnected"]) == ("kitchen", "192.0.2.1", True)
        assert data["serverClientLastConnectionDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"
        assert data["serverClientLastMessageDatetimeIsoFormat"] == "2026-01-01T09:00:00+00:00"

        client = ServerClient(readOnly=False)
        assert client.from_dict(data) == True
        assert (client.serverClientName, client.serverClientLastMessageDatetime) == ("kitchen", self.messageDatetime)

        for badData in (data | {"serverClientLastMessageDatetimeIsoFormat": "bad", "serverClientName": "refused"}, {"serverClientName": "refused"}, "bad"):
            assert client.from_dict(badData) == False
            assert client.serverClientName == "kitchen"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        client._serverClientName = 1
        assert client.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("serverClientName: kitchen", "serverClientIsConnected: True", "serverClientLastConnectionDatetimeIsoFormat: 2026-01-01T08:00:00+00:00", "serverClientLastMessageDatetimeIsoFormat: 2026-01-01T09:00:00+00:00"):
            assert line in text

        self.instance._serverClientName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
