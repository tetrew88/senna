"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classUpdated import *

class Test_classUpdated_u(unittest.TestCase):
    """
        testing class of the ClassUpdated

            attribute:
                classUpdated: class to test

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
        self.classUpdated = ClassUpdated(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUpdated, ClassUpdated)
        assert isinstance(self.classUpdated, ClassLifeCycleEvent)
        assert isinstance(self.classUpdated, ClassEvent)
        assert isinstance(self.classUpdated, Event)
        assert isinstance(self.classUpdated, MainClass)
        assert isinstance(self.classUpdated, Exception)

        assert self.classUpdated.id == 1
        assert self.classUpdated.targetId == 42
        assert self.classUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classUpdated.targetClassName == "TestTargetClass"
        assert self.classUpdated.targetClassId == 10
        assert self.classUpdated.targetClassCode == 0x100
        assert self.classUpdated.eventType == "classLifeCycleEvent"
        assert self.classUpdated.event == "class updated"
        assert self.classUpdated.classType == "ClassUpdated"
        assert self.classUpdated.className == "ClassUpdated"
        assert self.classUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassUpdated = ClassUpdated(readOnly=False)
        assert defaultClassUpdated.id == 0
        assert defaultClassUpdated.targetId == 0
        assert defaultClassUpdated.targetClassUuid == ""
        assert defaultClassUpdated.eventType == "classLifeCycleEvent"
        assert defaultClassUpdated.event == "class updated"
        assert defaultClassUpdated.classType == "ClassUpdated"
        assert defaultClassUpdated.className == "ClassUpdated"
        assert defaultClassUpdated.isConform == True

        with self.assertRaises(ClassUpdated):
            raise defaultClassUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassUpdated
        with self.assertRaises(ClassEvent):
            raise defaultClassUpdated
        with self.assertRaises(Event):
            raise defaultClassUpdated

        with self.assertRaises(TypeError):
            ClassUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            ClassUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUpdated.to_dict()
        createdEvent = ClassUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUpdated.to_json()
        createdEvent = ClassUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classUpdated.id
        assert createdEvent.targetId == self.classUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUpdated.to_bytes()
        createdEvent = ClassUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classUpdated.id
        assert createdEvent.targetId == self.classUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassUpdated(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassUpdated_identity",
            description="instance of class updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class updated event_identity",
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
                ClassUpdated.__init_from_dict__(instance.to_dict()),
                ClassUpdated.__init_from_json__(instance.to_json()),
                ClassUpdated.__init_from_bytes__(instance.to_bytes())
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
