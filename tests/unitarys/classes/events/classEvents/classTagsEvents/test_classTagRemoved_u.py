"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *

class Test_classTagRemoved_u(unittest.TestCase):
    """
        testing class of the ClassTagRemoved

            attribute:
                classTagRemoved: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTagRemoved = ClassTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagRemoved",
            event="class tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagRemoved, ClassTagRemoved)
        assert isinstance(self.classTagRemoved, ClassTagsEvent)
        assert isinstance(self.classTagRemoved, ClassEvent)
        assert isinstance(self.classTagRemoved, Event)
        assert isinstance(self.classTagRemoved, MainClass)
        assert isinstance(self.classTagRemoved, Exception)

        assert self.classTagRemoved.id == 1
        assert self.classTagRemoved.targetTag == "deprecated_tag"
        assert self.classTagRemoved.tagAction == "removed"
        assert self.classTagRemoved.targetId == 42
        assert self.classTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.classTagRemoved.targetClassName == "TestTargetClass"
        assert self.classTagRemoved.targetClassId == 10
        assert self.classTagRemoved.targetClassCode == 0x100
        assert self.classTagRemoved.eventType == "classTagRemoved"
        assert self.classTagRemoved.event == "class tag removed"
        assert self.classTagRemoved.classType == "ClassTagRemoved"
        assert self.classTagRemoved.className == "ClassTagRemoved"
        assert self.classTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassTagRemoved = ClassTagRemoved(readOnly=False)
        assert defaultClassTagRemoved.id == 0
        assert defaultClassTagRemoved.targetTag == ""
        assert defaultClassTagRemoved.tagAction == "removed"
        assert defaultClassTagRemoved.targetId == 0
        assert defaultClassTagRemoved.targetClassUuid == ""
        assert defaultClassTagRemoved.eventType == "classTagsEvent"
        assert defaultClassTagRemoved.event == "class tag removed"
        assert defaultClassTagRemoved.classType == "ClassTagRemoved"
        assert defaultClassTagRemoved.className == "ClassTagRemoved"
        assert defaultClassTagRemoved.isConform == True

        with self.assertRaises(ClassTagRemoved):
            raise defaultClassTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultClassTagRemoved

        with self.assertRaises(ClassEvent):
            raise defaultClassTagRemoved

        with self.assertRaises(Event):
            raise defaultClassTagRemoved

        with self.assertRaises(TypeError):
            ClassTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagRemoved.to_dict()
        createdEvent = ClassTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagRemoved.to_json()
        createdEvent = ClassTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagRemoved.id
        assert createdEvent.targetTag == self.classTagRemoved.targetTag
        assert createdEvent.tagAction == self.classTagRemoved.tagAction
        assert createdEvent.targetId == self.classTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagRemoved.to_bytes()
        createdEvent = ClassTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagRemoved.id
        assert createdEvent.targetTag == self.classTagRemoved.targetTag
        assert createdEvent.tagAction == self.classTagRemoved.tagAction
        assert createdEvent.targetId == self.classTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classTagsEvent_identity",
            event="class tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTagRemoved_identity",
            description="instance of class tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class tag removed event_identity",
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
                ClassTagRemoved.__init_from_dict__(instance.to_dict()),
                ClassTagRemoved.__init_from_json__(instance.to_json()),
                ClassTagRemoved.__init_from_bytes__(instance.to_bytes())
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
