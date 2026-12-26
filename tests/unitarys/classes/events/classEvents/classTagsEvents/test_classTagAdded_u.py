"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *

class Test_classTagAdded_u(unittest.TestCase):
    """
        testing class of the ClassTagAdded

            attribute:
                classTagAdded: class to test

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
        self.classTagAdded = ClassTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagAdded",
            event="class tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagAdded, ClassTagAdded)
        assert isinstance(self.classTagAdded, ClassTagsEvent)
        assert isinstance(self.classTagAdded, ClassEvent)
        assert isinstance(self.classTagAdded, Event)
        assert isinstance(self.classTagAdded, MainClass)
        assert isinstance(self.classTagAdded, Exception)

        assert self.classTagAdded.id == 1
        assert self.classTagAdded.targetTag == "production_ready"
        assert self.classTagAdded.tagAction == "added"
        assert self.classTagAdded.targetId == 42
        assert self.classTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.classTagAdded.targetClassName == "TestTargetClass"
        assert self.classTagAdded.targetClassId == 10
        assert self.classTagAdded.targetClassCode == 0x100
        assert self.classTagAdded.eventType == "classTagAdded"
        assert self.classTagAdded.event == "class tag added"
        assert self.classTagAdded.classType == "ClassTagAdded"
        assert self.classTagAdded.className == "ClassTagAdded"
        assert self.classTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassTagAdded = ClassTagAdded(readOnly=False)
        assert defaultClassTagAdded.id == 0
        assert defaultClassTagAdded.targetTag == ""
        assert defaultClassTagAdded.tagAction == "added"
        assert defaultClassTagAdded.targetId == 0
        assert defaultClassTagAdded.targetClassUuid == ""
        assert defaultClassTagAdded.eventType == "classTagsEvent"
        assert defaultClassTagAdded.event == "class tag added"
        assert defaultClassTagAdded.classType == "ClassTagAdded"
        assert defaultClassTagAdded.className == "ClassTagAdded"
        assert defaultClassTagAdded.isConform == True

        with self.assertRaises(ClassTagAdded):
            raise defaultClassTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultClassTagAdded

        with self.assertRaises(ClassEvent):
            raise defaultClassTagAdded

        with self.assertRaises(Event):
            raise defaultClassTagAdded

        with self.assertRaises(TypeError):
            ClassTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagAdded.to_dict()
        createdEvent = ClassTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTagAdded)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagAdded.to_json()
        createdEvent = ClassTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTagAdded)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagAdded.id
        assert createdEvent.targetTag == self.classTagAdded.targetTag
        assert createdEvent.tagAction == self.classTagAdded.tagAction
        assert createdEvent.targetId == self.classTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagAdded.to_bytes()
        createdEvent = ClassTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTagAdded)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagAdded.id
        assert createdEvent.targetTag == self.classTagAdded.targetTag
        assert createdEvent.tagAction == self.classTagAdded.tagAction
        assert createdEvent.targetId == self.classTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classTagsEvent_identity",
            event="class tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTagAdded_identity",
            description="instance of class tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class tag added event_identity",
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
                ClassTagAdded.__init_from_dict__(instance.to_dict()),
                ClassTagAdded.__init_from_json__(instance.to_json()),
                ClassTagAdded.__init_from_bytes__(instance.to_bytes())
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
