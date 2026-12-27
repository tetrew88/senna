"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.events.event import Event
from classes.events.messageEvents.messageComparisonEvents.messageDiffChecked import MessageDiffChecked
from classes.messages.message import *
from classes.monitors.monitor import Monitor

class Test_message_s(unittest.TestCase):
    """
        security testing class of the Message

            test scenarios:
                1. A signed message modified by somebody else is refused, whatever the modified data
                2. A message signed with another key, or without signature, is refused
                3. A signed message can not be modified by accident
                4. The secret key is never in the message
                5. The content and the signature are never in the text of the message
                6. The content never creates something else than an awaited class
                7. The damaged data received from the network never make the checks crash
                8. The signature is the same on two computers with different timezones
                9. The clone of a signed message is not a signed message
                10. The content is never in the event of a comparison
    """

    def setUp(self):
        self.secretKey = Message.create_secret_key()
        self.message = Message(id=4, messageSender="kitchen", messageRecipient="homeAutomationSystem", messageSubject="setLight", messageContent={"light": "on", "strEventDatetime": "a", "eventDatetimeIsoFormat": "b"}, extraData={"room": "salon"}, tags=["light"], timeToLive=60, readOnly=False)
        assert self.message.sign(self.secretKey) == True

    def test_security_modified_message(self):
        modifications = {
            "messageSender": "homeAutomationMediaSystem",
            "messageRecipient": "garage",
            "messageSubject": "openDoor",
            "messageContentName": "Event",
            "messageContent": {"light": "off", "strEventDatetime": "a", "eventDatetimeIsoFormat": "b"},
            "messageDatetimeIsoFormat": "2030-01-01T00:00:00+00:00",
            "messageSignature": "0" * 64,
            "id": 5,
            "uuid": "other uuid",
            "extraData": {},
            "tags": [],
            "timeToLive": 0,
            "priority": 3,
            "description": "other description",
            "sourceName": "other source",
            "instantiationDatetimeIsoFormat": "2030-01-01T00:00:00+00:00",
            "lastModificationDatetimeIsoFormat": "2030-01-01T00:00:00+00:00"
        }

        data = json.loads(self.message.to_json())
        assert Message.__init_from_dict__(data).check_signature(self.secretKey) == True

        for name in modifications:
            assert data[name] != modifications[name], name
            received = Message.__init_from_dict__(data | {name: modifications[name]})
            assert received.check_signature(self.secretKey) == False, name

        # a text of the content which looks like a local datetime of the core is signed too
        received = Message.__init_from_dict__(data | {"messageContent": data["messageContent"] | {"strEventDatetime": "c"}})
        assert received.check_signature(self.secretKey) == False

    def test_security_other_key(self):
        assert self.message.check_signature(Message.create_secret_key()) == False

        # somebody removes the signature
        received = Message.__init_from_dict__(self.message.to_dict() | {"messageSignature": ""})
        assert received.check_signature(self.secretKey) == False

        # an empty key or a short key never signs anything
        for secretKey in ("", "password", None, 1, b"a" * 64):
            assert self.message.check_signature(secretKey) == False
            assert Message(readOnly=False).sign(secretKey) == False

    def test_security_locked_message(self):
        self.message.messageContent["light"] = "off"
        self.message.extraData["room"] = "garage"

        assert self.message.update({"messageSubject": "openDoor"}) == False
        assert self.message.from_dict(Message().to_dict()) == False
        assert self.message.set_content_from_instance(Event(), ClassRegistry()) == False
        assert self.message.sign(self.secretKey) == False
        assert self.message.messageContent["light"] == "on"
        assert self.message.check_signature(self.secretKey) == True

    def test_security_secret_key_never_in_message(self):
        for exported in (self.message.to_json(), str(self.message), repr(self.message), str(self.message.__dict__)):
            assert self.secretKey not in exported

    def test_security_private_content(self):
        message = Message(messageContent={"password": "valeur-secrete"}, readOnly=False)
        message.sign(self.secretKey)

        for text in (str(message), repr(message)):
            assert "valeur-secrete" not in text
            assert message.messageSignature not in text

    def test_security_content_not_awaited(self):
        registry = ClassRegistry()

        with mock.patch("classes.registries.classRegistry.importlib.import_module") as importModule:
            for name in ("os", "os.system", "builtins.eval", "../../secret", "__init__"):
                message = Message(messageContentName=name, messageContent={"className": name})
                assert message.create_content_instance(registry) is None, name
            importModule.assert_not_called()

        with mock.patch.object(Monitor, "__init__") as init:
            message = Message(messageContentName="Monitor", messageContent={"className": "Monitor"})
            assert message.create_content_instance(registry, Event) is None
            init.assert_not_called()

    def test_security_damaged_data(self):
        data = self.message.to_dict()

        # a content with thousands of levels, sent to stop the program
        deepContent = {}
        for level in range(400):
            deepContent = {"level": deepContent}

        for badData in ({"messageContent": deepContent}, {"extraData": {"level": deepContent}}, {"messageSender": "\ud800"}):
            received = None

            try:
                received = Message.__init_from_dict__(data | badData)
            except Exception as error:
                pass

            if received is not None:
                assert received.check_signature(self.secretKey) == False

        for badSignature in ("é" * 64, "a" * 63, None, 1, ["a"] * 64):
            with self.assertRaises(TypeError):
                Message.__init_from_dict__(data | {"messageSignature": badSignature})

    def test_security_other_timezone(self):
        data = self.message.to_dict()

        # the texts for the users are in the local time: they change from a computer to another
        with mock.patch.object(MainClass, "get_str_datetime", return_value="other local time"):
            received = Message.__init_from_dict__(data)
            assert received.to_dict()["strMessageDatetime"] == "other local time"
            assert received.check_signature(self.secretKey) == True
            assert received.checksum == self.message.checksum

    def test_security_clone(self):
        clone = self.message.clone(readOnly=False)
        assert clone.check_signature(self.secretKey) == False
        assert clone.sign(self.secretKey) == True
        assert clone.check_signature(self.secretKey) == True
        assert clone.uuid != self.message.uuid

    def test_security_content_in_a_comparison(self):
        event = MessageDiffChecked(readOnly=False)
        assert event.compare_instances(Message(messageContent={"password": "valeur-secrete"}), Message(messageContent={"password": "autre-secret"})) == True
        assert event.isEqual == False
        assert event.differences["messageContent"] == {"old": "hidden", "new": "hidden"}

        for text in (event.to_json(), str(event)):
            assert "valeur-secrete" not in text
            assert "autre-secret" not in text

        # two messages with the same content: nothing to hide
        assert event.compare_instances(self.message, self.message) == True
        assert "messageContent" not in event.differences
