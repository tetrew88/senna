"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *

class Test_classDeleted_u(unittest.TestCase):
    """
        testing class of the ClassDeleted

            attribute:
                classDeleted: class to test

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
        self.classDeleted = ClassDeleted(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDeleted, ClassDeleted)
        assert isinstance(self.classDeleted, ClassLifeCycleEvent)
        assert isinstance(self.classDeleted, ClassEvent)
        assert isinstance(self.classDeleted, Event)
        assert isinstance(self.classDeleted, MainClass)
        assert isinstance(self.classDeleted, Exception)

        assert self.classDeleted.id == 1
        assert self.classDeleted.targetId == 42
        assert self.classDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.classDeleted.targetClassName == "TestTargetClass"
        assert self.classDeleted.targetClassId == 10
        assert self.classDeleted.targetClassCode == 0x100
        assert self.classDeleted.eventType == "classLifeCycleEvent"
        assert self.classDeleted.event == "class deleted"
        assert self.classDeleted.classType == "ClassDeleted"
        assert self.classDeleted.className == "ClassDeleted"
        assert self.classDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDeleted = ClassDeleted(readOnly=False)
        assert defaultClassDeleted.id == 0
        assert defaultClassDeleted.targetId == 0
        assert defaultClassDeleted.targetClassUuid == ""
        assert defaultClassDeleted.eventType == "classLifeCycleEvent"
        assert defaultClassDeleted.event == "class deleted"
        assert defaultClassDeleted.classType == "ClassDeleted"
        assert defaultClassDeleted.className == "ClassDeleted"
        assert defaultClassDeleted.isConform == True

        with self.assertRaises(ClassDeleted):
            raise defaultClassDeleted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassDeleted
        with self.assertRaises(ClassEvent):
            raise defaultClassDeleted
        with self.assertRaises(Event):
            raise defaultClassDeleted

        with self.assertRaises(TypeError):
            ClassDeleted(id="bad_int")
        with self.assertRaises(TypeError):
            ClassDeleted(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassDeleted(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDeleted.to_dict()
        createdEvent = ClassDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDeleted.to_json()
        createdEvent = ClassDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classDeleted.id
        assert createdEvent.targetId == self.classDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDeleted.to_bytes()
        createdEvent = ClassDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classDeleted.id
        assert createdEvent.targetId == self.classDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassDeleted(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassDeleted_identity",
            description="instance of class deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class deleted event_identity",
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
                ClassDeleted.__init_from_dict__(instance.to_dict()),
                ClassDeleted.__init_from_json__(instance.to_json()),
                ClassDeleted.__init_from_bytes__(instance.to_bytes())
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
