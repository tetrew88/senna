"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerializationEvent import *

class Test_classSerializationEvent_u(unittest.TestCase):
    """
        testing class of the ClassSerializationEvent

            attribute:
                classSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classSerializationEvent = ClassSerializationEvent(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerializationEvent",
            event="class serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.classSerializationEvent, ClassEvent)
        assert isinstance(self.classSerializationEvent, Event)
        assert isinstance(self.classSerializationEvent, MainClass)
        assert isinstance(self.classSerializationEvent, Exception)

        assert self.classSerializationEvent.id == 1
        assert self.classSerializationEvent.serializationFormat == "json"
        assert self.classSerializationEvent.targetId == 42
        assert self.classSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classSerializationEvent.eventType == "classSerializationEvent"
        assert self.classSerializationEvent.classType == "ClassSerializationEvent"
        assert self.classSerializationEvent.className == "ClassSerializationEvent"
        assert self.classSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classSerializationEvent"
        assert defaultEvent.event == "class serialization event"
        assert defaultEvent.classType == "ClassSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSerializationEvent.to_dict()
        createdEvent = ClassSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSerializationEvent.to_json()
        createdEvent = ClassSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.serializationFormat == self.classSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSerializationEvent.to_bytes()
        createdEvent = ClassSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.serializationFormat == self.classSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.classSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.classSerializationEvent.serializationFormat = "bytes"
        assert self.classSerializationEvent.serializationFormat == "bytes"

        self.classSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classSerializationEvent.serializationFormat = "dict"
        self.classSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.classSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.classSerializationEvent, "_serializationFormat", new=123):
            assert self.classSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.classSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.classSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classSerializationEvent.update(updateData) == True
        assert self.classSerializationEvent.id == 99
        assert self.classSerializationEvent.serializationFormat == "bytes"
        assert self.classSerializationEvent.targetId == 88

        assert self.classSerializationEvent.update(False) == False
        assert self.classSerializationEvent.update({"unknownOnly": 123}) == False

        self.classSerializationEvent._readOnly = True
        assert self.classSerializationEvent.update(updateData) == False
        self.classSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classSerializationEvent, 'check_conformity', return_value=False):
            assert self.classSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.classSerializationEvent.from_dict(data) == True
        assert self.classSerializationEvent.serializationFormat == "dict"
        assert self.classSerializationEvent.targetId == 77

        assert self.classSerializationEvent.from_dict(False) == False
        assert self.classSerializationEvent.from_dict({"bad": "dict"}) == False

        self.classSerializationEvent._readOnly = True
        assert self.classSerializationEvent.from_dict(data) == False
        self.classSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.classSerializationEvent) == "class not conform"