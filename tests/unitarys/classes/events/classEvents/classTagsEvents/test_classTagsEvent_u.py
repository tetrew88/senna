"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *

class Test_classTagsEvent_u(unittest.TestCase):
    """
        testing class of the ClassTagsEvent

            attribute:
                classTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
        self.classTagsEvent = ClassTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagsEvent",
            event="class tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagsEvent, ClassTagsEvent)
        assert isinstance(self.classTagsEvent, ClassEvent)
        assert isinstance(self.classTagsEvent, Event)
        assert isinstance(self.classTagsEvent, MainClass)
        assert isinstance(self.classTagsEvent, Exception)

        assert self.classTagsEvent.id == 1
        assert self.classTagsEvent.tagAction == "added"
        assert self.classTagsEvent.targetTag == "critical_sensor"
        assert self.classTagsEvent.targetId == 42
        assert self.classTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classTagsEvent.targetClassName == "TestTargetClass"
        assert self.classTagsEvent.targetClassId == 10
        assert self.classTagsEvent.targetClassCode == 0x100
        assert self.classTagsEvent.eventType == "classTagsEvent"
        assert self.classTagsEvent.event == "class tags event"
        assert self.classTagsEvent.classType == "ClassTagsEvent"
        assert self.classTagsEvent.className == "ClassTagsEvent"
        assert self.classTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassTagsEvent = ClassTagsEvent(readOnly=False)
        assert defaultClassTagsEvent.id == 0
        assert defaultClassTagsEvent.tagAction == ""
        assert defaultClassTagsEvent.targetTag == ""
        assert defaultClassTagsEvent.targetId == 0
        assert defaultClassTagsEvent.targetClassUuid == ""
        assert defaultClassTagsEvent.eventType == "classTagsEvent"
        assert defaultClassTagsEvent.event == "class tags event"
        assert defaultClassTagsEvent.classType == "ClassTagsEvent"
        assert defaultClassTagsEvent.className == "ClassTagsEvent"
        assert defaultClassTagsEvent.isConform == True

        with self.assertRaises(ClassTagsEvent):
            raise defaultClassTagsEvent

        with self.assertRaises(ClassEvent):
            raise defaultClassTagsEvent

        with self.assertRaises(Event):
            raise defaultClassTagsEvent

        with self.assertRaises(TypeError):
            ClassTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagsEvent.to_dict()
        createdEvent = ClassTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagsEvent.to_json()
        createdEvent = ClassTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagsEvent.id
        assert createdEvent.tagAction == self.classTagsEvent.tagAction
        assert createdEvent.targetTag == self.classTagsEvent.targetTag
        assert createdEvent.targetId == self.classTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagsEvent.to_bytes()
        createdEvent = ClassTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagsEvent.id
        assert createdEvent.tagAction == self.classTagsEvent.tagAction
        assert createdEvent.targetTag == self.classTagsEvent.targetTag
        assert createdEvent.targetId == self.classTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.classTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.classTagsEvent.tagAction = "removed"
        assert self.classTagsEvent.tagAction == "removed"

        self.classTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classTagsEvent.tagAction = "updated"
        self.classTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.classTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.classTagsEvent.targetTag = "maintenance_mode"
        assert self.classTagsEvent.targetTag == "maintenance_mode"

        self.classTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classTagsEvent.targetTag = "blocked"
        self.classTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.classTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.classTagsEvent, "_tagAction", new=123):
            assert self.classTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.classTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.classTagsEvent, "_targetTag", new=123):
            assert self.classTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classTagsEvent.check_attributes_conformity() == False

        with patch.object(self.classTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.classTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classTagsEvent.update(updateData) == True
        assert self.classTagsEvent.id == 99
        assert self.classTagsEvent.tagAction == "removed"
        assert self.classTagsEvent.targetTag == "obsolete_tag"
        assert self.classTagsEvent.targetId == 88

        assert self.classTagsEvent.update(False) == False
        assert self.classTagsEvent.update({"unknownOnly": 123}) == False

        self.classTagsEvent._readOnly = True
        assert self.classTagsEvent.update(updateData) == False
        self.classTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classTagsEvent, 'check_conformity', return_value=False):
            assert self.classTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.classTagsEvent.from_dict(data) == True
        assert self.classTagsEvent.tagAction == "updated"
        assert self.classTagsEvent.targetTag == "new_tag"

        assert self.classTagsEvent.from_dict(False) == False
        assert self.classTagsEvent.from_dict({"bad": "dict"}) == False

        self.classTagsEvent._readOnly = True
        assert self.classTagsEvent.from_dict(data) == False
        self.classTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classTagsEvent, 'check_conformity', return_value=False):
            assert str(self.classTagsEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classTagsEvent_identity",
            event="class tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTagsEvent_identity",
            description="instance of class tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class tags event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                ClassTagsEvent.__init_from_dict__(instance.to_dict()),
                ClassTagsEvent.__init_from_json__(instance.to_json()),
                ClassTagsEvent.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
