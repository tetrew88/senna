"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *

class Test_classSerialized_u(unittest.TestCase):
    """
        testing class of the ClassSerialized

            attribute:
                classSerialized: class to test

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
        self.classSerialized = ClassSerialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerialized",
            event="class serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSerialized, ClassSerialized)
        assert isinstance(self.classSerialized, ClassEvent)
        assert isinstance(self.classSerialized, Event)
        assert isinstance(self.classSerialized, MainClass)
        assert isinstance(self.classSerialized, Exception)

        assert self.classSerialized.id == 1
        assert self.classSerialized.serializationFormat == "json"
        assert self.classSerialized.targetId == 42
        assert self.classSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classSerialized.targetClassName == "TestTargetClass"
        assert self.classSerialized.targetClassId == 10
        assert self.classSerialized.targetClassCode == 0x100
        assert self.classSerialized.eventType == "classSerialized"
        assert self.classSerialized.event == "class serialized"
        assert self.classSerialized.classType == "ClassSerialized"
        assert self.classSerialized.className == "ClassSerialized"
        assert self.classSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassSerialized = ClassSerialized(readOnly=False)
        assert defaultClassSerialized.id == 0
        assert defaultClassSerialized.serializationFormat == "json"
        assert defaultClassSerialized.targetId == 0
        assert defaultClassSerialized.targetClassUuid == ""
        assert defaultClassSerialized.eventType == "classSerialized"
        assert defaultClassSerialized.event == "class serialized"
        assert defaultClassSerialized.classType == "ClassSerialized"
        assert defaultClassSerialized.className == "ClassSerialized"
        assert defaultClassSerialized.isConform == True

        with self.assertRaises(ClassSerialized):
            raise defaultClassSerialized

        with self.assertRaises(ClassEvent):
            raise defaultClassSerialized

        with self.assertRaises(Event):
            raise defaultClassSerialized

        with self.assertRaises(TypeError):
            ClassSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassSerialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSerialized.to_dict()
        createdEvent = ClassSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSerialized.to_json()
        createdEvent = ClassSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSerialized)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSerialized.to_bytes()
        createdEvent = ClassSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSerialized)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.classSerialized.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.classSerialized.serializationFormat = "bytes"
        assert self.classSerialized.serializationFormat == "bytes"

        self.classSerialized._readOnly = True
        with self.assertRaises(PermissionError):
            self.classSerialized.serializationFormat = "dict"
        self.classSerialized._readOnly = False

        with self.assertRaises(TypeError):
            self.classSerialized.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.classSerialized.check_serializationFormat_conformity() == True
        with mock.patch.object(self.classSerialized, "_serializationFormat", new=123):
            assert self.classSerialized.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classSerialized.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classSerialized.check_attributes_conformity() == False

        with patch.object(self.classSerialized, 'check_serializationFormat_conformity', return_value=False):
            assert self.classSerialized.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classSerialized.update(updateData) == True
        assert self.classSerialized.id == 99
        assert self.classSerialized.serializationFormat == "bytes"
        assert self.classSerialized.targetId == 88

        assert self.classSerialized.update(False) == False
        assert self.classSerialized.update({"unknownOnly": 123}) == False

        self.classSerialized._readOnly = True
        assert self.classSerialized.update(updateData) == False
        self.classSerialized._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classSerialized.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classSerialized.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classSerialized, 'check_conformity', return_value=False):
            assert self.classSerialized.to_dict() == {}

    def test_from_dict(self):
        data = self.classSerialized.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.classSerialized.from_dict(data) == True
        assert self.classSerialized.serializationFormat == "dict"
        assert self.classSerialized.targetId == 77

        assert self.classSerialized.from_dict(False) == False
        assert self.classSerialized.from_dict({"bad": "dict"}) == False

        self.classSerialized._readOnly = True
        assert self.classSerialized.from_dict(data) == False
        self.classSerialized._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classSerialized)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classSerialized, 'check_conformity', return_value=False):
            assert str(self.classSerialized) == "class not conform"