"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *

class Test_classDeserialized_u(unittest.TestCase):
    """
        testing class of the ClassDeserialized

            attribute:
                classDeserialized: class to test

            test list:
                class conformity
                creation

                properties:
                    deserializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_deserializationFormat_conformity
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
        self.classDeserialized = ClassDeserialized(
            id=1,
            deserializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classDeserialized",
            event="class deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )


    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDeserialized, ClassDeserialized)
        assert isinstance(self.classDeserialized, ClassEvent)
        assert isinstance(self.classDeserialized, Event)
        assert isinstance(self.classDeserialized, MainClass)
        assert isinstance(self.classDeserialized, Exception)

        assert self.classDeserialized.id == 1
        assert self.classDeserialized.deserializationFormat == "json"
        assert self.classDeserialized.targetId == 42
        assert self.classDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classDeserialized.targetClassName == "TestTargetClass"
        assert self.classDeserialized.targetClassId == 10
        assert self.classDeserialized.targetClassCode == 0x100
        assert self.classDeserialized.eventType == "classDeserialized"
        assert self.classDeserialized.event == "class deserialized"
        assert self.classDeserialized.classType == "ClassDeserialized"
        assert self.classDeserialized.className == "ClassDeserialized"
        assert self.classDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDeserialized = ClassDeserialized(readOnly=False)
        assert defaultClassDeserialized.id == 0
        assert defaultClassDeserialized.deserializationFormat == "json"
        assert defaultClassDeserialized.targetId == 0
        assert defaultClassDeserialized.targetClassUuid == ""
        assert defaultClassDeserialized.eventType == "classDeserialized"
        assert defaultClassDeserialized.event == "class deserialized"
        assert defaultClassDeserialized.classType == "ClassDeserialized"
        assert defaultClassDeserialized.className == "ClassDeserialized"
        assert defaultClassDeserialized.isConform == True

        with self.assertRaises(ClassDeserialized):
            raise defaultClassDeserialized

        with self.assertRaises(ClassEvent):
            raise defaultClassDeserialized

        with self.assertRaises(Event):
            raise defaultClassDeserialized

        with self.assertRaises(TypeError):
            ClassDeserialized(deserializationFormat=123)
        with self.assertRaises(TypeError):
            ClassDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDeserialized.to_dict()
        createdEvent = ClassDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.deserializationFormat == validDict["deserializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_dict__({"deserializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDeserialized.to_json()
        createdEvent = ClassDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDeserialized)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.deserializationFormat == self.classDeserialized.deserializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_json__(json.dumps({"deserializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDeserialized.to_bytes()
        createdEvent = ClassDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDeserialized)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.deserializationFormat == self.classDeserialized.deserializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_bytes__(json.dumps({"deserializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_deserializationFormat(self):
        assert self.classDeserialized.deserializationFormat == "json"

    def test_deserializationFormat_setter(self):
        self.classDeserialized.deserializationFormat = "bytes"
        assert self.classDeserialized.deserializationFormat == "bytes"

        self.classDeserialized._readOnly = True
        with self.assertRaises(PermissionError):
            self.classDeserialized.deserializationFormat = "dict"
        self.classDeserialized._readOnly = False

        with self.assertRaises(TypeError):
            self.classDeserialized.deserializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_deserializationFormat_conformity(self):
        assert self.classDeserialized.check_deserializationFormat_conformity() == True
        with mock.patch.object(self.classDeserialized, "_deserializationFormat", new=123):
            assert self.classDeserialized.check_deserializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classDeserialized.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classDeserialized.check_attributes_conformity() == False

        with patch.object(self.classDeserialized, 'check_deserializationFormat_conformity', return_value=False):
            assert self.classDeserialized.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "deserializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classDeserialized.update(updateData) == True
        assert self.classDeserialized.id == 99
        assert self.classDeserialized.deserializationFormat == "bytes"
        assert self.classDeserialized.targetId == 88

        assert self.classDeserialized.update(False) == False
        assert self.classDeserialized.update({"unknownOnly": 123}) == False

        self.classDeserialized._readOnly = True
        assert self.classDeserialized.update(updateData) == False
        self.classDeserialized._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classDeserialized.to_dict()
        assert data["id"] == 1
        assert data["deserializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classDeserialized.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classDeserialized, 'check_conformity', return_value=False):
            assert self.classDeserialized.to_dict() == {}

    def test_from_dict(self):
        data = self.classDeserialized.to_dict()
        data["deserializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.classDeserialized.from_dict(data) == True
        assert self.classDeserialized.deserializationFormat == "dict"
        assert self.classDeserialized.targetId == 77

        assert self.classDeserialized.from_dict(False) == False
        assert self.classDeserialized.from_dict({"bad": "dict"}) == False

        self.classDeserialized._readOnly = True
        assert self.classDeserialized.from_dict(data) == False
        self.classDeserialized._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classDeserialized)
        assert "id: 1" in strOutput
        assert "deserializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classDeserialized, 'check_conformity', return_value=False):
            assert str(self.classDeserialized) == "class not conform"