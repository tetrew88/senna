"""extra import"""
import unittest
from datetime import timedelta
from unittest import mock

"""core imports"""
from classes.events.event import Event
from classes.messages.message import *
from classes.monitors.monitor import Monitor
from tests.commons.commonClassTests_u import *

SECRET_KEY = "a" * 64
OTHER_SECRET_KEY = "b" * 64

class Test_message_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Message

            heritage:
                CommonClassTests_u

            attributes:
                message: class to test
                registry: registry of the classes, used for the contents

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                check_content_conformity
                check_signature_conformity
                check_secret_key_conformity
                create_secret_key
                properties
                messageContent copies
                check methods
                set_content_from_instance
                set_content_from_instance refusals
                create_content_instance
                create_content_instance refusals
                sign
                sign refusals
                check_signature
                is_recent
                compute_signature
                update
                to_dict
                from_dict
                __str__
    """

    coreClass = Message

    def setUp(self):
        self.message = Message(id=1, readOnly=False, messageSender="kitchen", messageRecipient="homeAutomationSystem", messageSubject="setLight", messageContent={"light": "table", "values": [1, 2.5, None]})
        self.instance = self.message
        self.registry = ClassRegistry()

    def test_class_conformity(self):
        assert isinstance(self.message, MainClass)
        assert self.message.classType == "Message"
        assert self.message.className == "Message"
        assert self.message.isConform == True

    def test_creation(self):
        assert self.message.id == 1
        assert self.message.messageSender == "kitchen"
        assert self.message.messageRecipient == "homeAutomationSystem"
        assert self.message.messageSubject == "setLight"
        assert self.message.messageContentName == ""
        assert self.message.messageContent == {"light": "table", "values": [1, 2.5, None]}
        assert self.message.messageSignature == ""
        assert self.message.messageIsSigned == False
        assert self.message.messageDatetime.tzinfo == timezone.utc

        message = Message()
        assert message.readOnly == True
        assert message.messageSender == message.messageRecipient == message.messageSubject == ""
        assert message.messageContent == {}

        # a datetime of another timezone is kept in UTC
        message = Message(messageDatetime=datetime(2026, 12, 27, 14, 30, tzinfo=timezone(timedelta(hours=1))))
        assert message.messageDatetimeIsoFormat == "2026-12-27T13:30:00+00:00"

    def test_creation_with_bad_values(self):
        for values in ({"id": "bad"}, {"messageSender": 1}, {"messageRecipient": None}, {"messageSubject": 1}, {"messageContentName": 1}, {"messageContent": "bad"}, {"messageDatetime": "bad"}, {"messageSignature": "bad"}):
            with self.assertRaises(TypeError):
                Message(**values)

        with self.assertRaises(ValueError):
            Message(messageDatetime=datetime.min.replace(tzinfo=timezone(timedelta(hours=5))))

    def test_check_content_conformity(self):
        for content in ({}, {"room": "kitchen"}, {"values": [1, 2.5, None, True, {"été": []}]}):
            assert Message.check_content_conformity(content) == True, content

        circular = {}
        circular["itself"] = circular

        for content in (None, [], "text", {1: "a"}, {"a": {1: "b"}}, {"a": (1, 2)}, {"a": b"b"}, {"a": MainClass()}, {"a": float("nan")}, circular):
            assert Message.check_content_conformity(content) == False

    def test_check_signature_conformity(self):
        for signature in ("", "0123456789abcdef" * 4):
            assert Message.check_signature_conformity(signature) == True, signature
        for signature in (None, 1, "a", "a" * 63, "a" * 65, "A" * 64, "g" * 64, "é" * 64, b"a" * 64):
            assert Message.check_signature_conformity(signature) == False, signature

    def test_check_secret_key_conformity(self):
        for secretKey in ("a" * 32, "é" * 40, SECRET_KEY):
            assert Message.check_secret_key_conformity(secretKey) == True, secretKey
        for secretKey in (None, "", "a" * 31, b"a" * 64, "\ud800" * 40):
            assert Message.check_secret_key_conformity(secretKey) == False

    def test_create_secret_key(self):
        secretKey = Message.create_secret_key()
        assert len(secretKey) == 64
        assert Message.check_secret_key_conformity(secretKey) == True
        assert Message.create_secret_key() != secretKey

    def test_properties(self):
        for name in ("messageSender", "messageRecipient", "messageSubject", "messageContentName"):
            version = self.message.instanceVersion
            setattr(self.message, name, "new value")
            assert getattr(self.message, name) == "new value"
            assert self.message.instanceVersion == version + 1

            with self.assertRaises(TypeError):
                setattr(self.message, name, 1)

        self.message.messageContent = {"new": 1}
        assert self.message.messageContent == {"new": 1}
        with self.assertRaises(TypeError):
            self.message.messageContent = {1: "bad"}

        assert self.message.messageDatetimeIsoFormat == self.message.messageDatetime.isoformat()
        assert self.message.strMessageDatetime == MainClass.get_str_datetime(self.message.messageDatetime)

        for name in ("messageDatetime", "strMessageDatetime", "messageDatetimeIsoFormat", "messageSignature", "messageIsSigned"):
            with self.assertRaises(PermissionError):
                setattr(self.message, name, "new value")

        self.message.lock()
        for name in ("messageSender", "messageRecipient", "messageSubject", "messageContentName", "messageContent"):
            with self.assertRaises(PermissionError):
                setattr(self.message, name, "new value")

    def test_messageContent_copies(self):
        content = {"values": [1]}
        message = Message(messageContent=content, readOnly=False)
        content["values"].append(2)
        assert message.messageContent == {"values": [1]}

        message.messageContent = content
        content["values"].append(3)
        assert message.messageContent == {"values": [1, 2]}

        # locked: the content given is a copy
        message.lock()
        message.messageContent["values"].append(4)
        assert message.messageContent == {"values": [1, 2]}

    def test_check_methods(self):
        for name, badValue in [("messageSender", 1), ("messageRecipient", None), ("messageSubject", 1), ("messageContentName", 1), ("messageContent", {1: "bad"}), ("messageDatetime", "bad"), ("messageSignature", "bad")]:
            message = Message()
            assert getattr(message, f"check_{name}_conformity")() == True
            setattr(message, f"_{name}", badValue)
            assert getattr(message, f"check_{name}_conformity")() == False
            assert message.check_attributes_conformity() == False
            assert message.to_dict() == {}

        message = Message()
        message._id = "bad"
        assert message.check_attributes_conformity() == False

    def test_set_content_from_instance(self):
        event = Event(event="light on")
        version = self.message.instanceVersion

        assert self.message.set_content_from_instance(event, self.registry) == True
        assert self.message.messageContentName == "Event"
        assert self.message.messageContent == event.to_dict()
        assert self.message.instanceVersion == version + 1
        assert self.message.isConform == True

    def test_set_content_from_instance_refusals(self):
        badEvent = Event()
        badEvent._id = "bad"
        unknownEvent = type("RainDetected", (Event,), {})()
        data = self.message.to_dict()

        for instance, registry in [("bad", self.registry), (None, self.registry), (Event(), None), (badEvent, self.registry), (unknownEvent, self.registry), (Event(extraData={"values": (1, 2)}), self.registry)]:
            assert self.message.set_content_from_instance(instance, registry) == False
        assert self.message.to_dict() == data

        self.message.lock()
        assert self.message.set_content_from_instance(Event(), self.registry) == False

    def test_create_content_instance(self):
        event = Event(event="light on")
        self.message.set_content_from_instance(event, self.registry)

        for awaitedClass in (MainClass, Event):
            rebuilt = self.message.create_content_instance(self.registry, awaitedClass)
            assert type(rebuilt) is Event
            assert rebuilt == event
            assert rebuilt.uuid == event.uuid

    def test_create_content_instance_refusals(self):
        # simple dict
        assert self.message.create_content_instance(self.registry) is None

        self.message.set_content_from_instance(Event(), self.registry)
        assert self.message.create_content_instance(None) is None
        assert self.message.create_content_instance(self.registry, Monitor) is None

        self.message.messageContentName = "Unknown"
        assert self.message.create_content_instance(self.registry) is None

    def test_sign(self):
        oldDatetime = self.message.messageDatetime

        assert self.message.sign(SECRET_KEY) == True
        assert self.message.messageIsSigned == True
        assert self.message.readOnly == True
        assert self.message.messageDatetime > oldDatetime
        assert self.message.isConform == True
        assert self.message.check_signature(SECRET_KEY) == True

        # unlocked, modified, then signed again
        signature = self.message.messageSignature
        self.message.unlock()
        self.message.messageSubject = "other subject"
        assert self.message.check_signature(SECRET_KEY) == False
        assert self.message.sign(SECRET_KEY) == True
        assert self.message.check_signature(SECRET_KEY) == True
        assert self.message.messageSignature != signature

    def test_sign_refusals(self):
        data = self.message.to_dict()

        assert self.message.sign("short key") == False
        assert self.message.sign(None) == False

        for problem in ({"return_value": ""}, {"side_effect": RuntimeError()}):
            with mock.patch.object(Message, "compute_signature", **problem):
                assert self.message.sign(SECRET_KEY) == False
        assert self.message.to_dict() == data

        self.message._id = "bad"
        assert self.message.sign(SECRET_KEY) == False
        assert self.message.readOnly == False

        assert Message().sign(SECRET_KEY) == False

    def test_check_signature(self):
        assert self.message.check_signature(SECRET_KEY) == False

        self.message.sign(SECRET_KEY)
        assert self.message.check_signature(SECRET_KEY) == True
        for secretKey in (OTHER_SECRET_KEY, "", None):
            assert self.message.check_signature(secretKey) == False

    def test_is_recent(self):
        for age, isRecent in [(0, True), (200, True), (-200, True), (400, False), (-400, False)]:
            message = Message(messageDatetime=datetime.now(timezone.utc) - timedelta(seconds=age))
            assert message.is_recent() == isRecent, age

        message = Message(messageDatetime=datetime.now(timezone.utc) - timedelta(seconds=20))
        assert message.is_recent(60) == True
        assert message.is_recent(10.5) == False
        for maxAge in (True, None, "60", float("nan")):
            assert message.is_recent(maxAge) == False

    def test_compute_signature(self):
        signature = self.message.compute_signature(SECRET_KEY)
        assert len(signature) == 64
        assert self.message.compute_signature(SECRET_KEY) == signature
        assert self.message.compute_signature(OTHER_SECRET_KEY) != signature
        assert self.message.compute_signature("short key") == ""

        # data which can not be written in json
        with mock.patch.object(Message, "to_dict", return_value={"messageSignature": "", "bad": object()}):
            assert self.message.compute_signature(SECRET_KEY) == ""

        self.message._id = "bad"
        assert self.message.compute_signature(SECRET_KEY) == ""

    def test_update(self):
        newValues = {"messageSender": "garage", "messageRecipient": "mediaSystem", "messageSubject": "play", "messageContentName": "Event", "messageContent": {"song": "test"}}

        assert self.message.update(newValues | {"id": 5, "unknown": 1}) == True
        for name in newValues:
            assert getattr(self.message, name) == newValues[name]
        assert self.message.id == 5

        assert self.message.update({"messageSubject": "stop"}) == True
        assert self.message.update({"unknown": 1}) == False
        assert self.message.update("bad") == False

        self.message.lock()
        assert self.message.update({"messageSubject": "play"}) == False

    def test_to_dict(self):
        data = self.message.to_dict()
        for name in ("messageSender", "messageRecipient", "messageSubject", "messageContentName", "messageContent", "messageDatetimeIsoFormat", "strMessageDatetime", "messageSignature"):
            assert data[name] == getattr(self.message, name)
        assert data["checksum"] == self.message.checksum
        assert "checksum" not in self.message.to_dict(excludeChecksum=True)

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.message.to_dict() == {}

    def test_from_dict(self):
        self.message.sign(SECRET_KEY)
        data = self.message.to_dict()

        message = Message(readOnly=False)
        assert message.from_dict(data) == True
        assert message == self.message
        assert message.check_signature(SECRET_KEY) == True

        # locked, then bad values: nothing changes
        assert message.from_dict(data) == False
        message.unlock()
        savedData = message.to_dict()
        for badData in ("bad", {}, data | {"messageSignature": "bad"}, data | {"messageContent": 1}, data | {"messageDatetimeIsoFormat": "bad"}, data | {"id": "bad"}):
            assert message.from_dict(badData) == False
            assert message.to_dict() == savedData

    def test__str__(self):
        self.message.sign(SECRET_KEY)
        text = str(self.message)
        for name in ("messageSender", "messageRecipient", "messageSubject", "messageContentName", "strMessageDatetime", "messageDatetimeIsoFormat", "messageIsSigned"):
            assert f"{name}: {getattr(self.message, name)}\n" in text

        self.message._messageSender = None
        assert str(self.message) == NOT_CONFORM_TEXT
