"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classMetadataEvent import *

class Test_classMetadataEvent_u(unittest.TestCase):
    """
        testing class of the ClassMetadataEvent

            attribute:
                classMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.classMetadataEvent = ClassMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.classMetadataEvent, ClassEvent)
        assert isinstance(self.classMetadataEvent, Event)
        assert isinstance(self.classMetadataEvent, MainClass)
        assert isinstance(self.classMetadataEvent, Exception)

        assert self.classMetadataEvent.id == 1
        assert self.classMetadataEvent.metadataField == "extraData"
        assert self.classMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.classMetadataEvent.targetId == 42
        assert self.classMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classMetadataEvent.eventType == "classMetadataEvent"
        assert self.classMetadataEvent.classType == "ClassMetadataEvent"
        assert self.classMetadataEvent.className == "ClassMetadataEvent"
        assert self.classMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classMetadataEvent"
        assert defaultEvent.event == "class metadata event"
        assert defaultEvent.classType == "ClassMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            ClassMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classMetadataEvent.to_dict()
        createdEvent = ClassMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classMetadataEvent.to_json()
        createdEvent = ClassMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == self.classMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.classMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classMetadataEvent.to_bytes()
        createdEvent = ClassMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == self.classMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.classMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.classMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.classMetadataEvent.metadataField = "description"
        assert self.classMetadataEvent.metadataField == "description"

        self.classMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classMetadataEvent.metadataField = "blocked"
        self.classMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.classMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.classMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.classMetadataEvent.modifiedKeys == ["host", "port"]

        self.classMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classMetadataEvent.modifiedKeys = ["blocked"]
        self.classMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.classMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.classMetadataEvent, "_metadataField", new=123):
            assert self.classMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.classMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.classMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.classMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.classMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.classMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classMetadataEvent.update(updateData) == True
        assert self.classMetadataEvent.id == 99
        assert self.classMetadataEvent.metadataField == "sourceName"
        assert self.classMetadataEvent.modifiedKeys == ["origin"]
        assert self.classMetadataEvent.targetId == 88

        assert self.classMetadataEvent.update(False) == False
        assert self.classMetadataEvent.update({"unknownOnly": 123}) == False

        self.classMetadataEvent._readOnly = True
        assert self.classMetadataEvent.update(updateData) == False
        self.classMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classMetadataEvent, 'check_conformity', return_value=False):
            assert self.classMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.classMetadataEvent.from_dict(data) == True
        assert self.classMetadataEvent.metadataField == "description"
        assert self.classMetadataEvent.modifiedKeys == ["summary"]

        assert self.classMetadataEvent.from_dict(False) == False
        assert self.classMetadataEvent.from_dict({"bad": "dict"}) == False

        self.classMetadataEvent._readOnly = True
        assert self.classMetadataEvent.from_dict(data) == False
        self.classMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.classMetadataEvent) == "class not conform"