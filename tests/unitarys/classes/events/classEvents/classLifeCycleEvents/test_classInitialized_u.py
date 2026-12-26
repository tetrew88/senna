"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classInitialized import *

class Test_classInitialized_u(unittest.TestCase):
    """
        testing class of the ClassInitialized

            attribute:
                classInitialized: class to test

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
        self.classInitialized = ClassInitialized(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classInitialized, ClassInitialized)
        assert isinstance(self.classInitialized, ClassLifeCycleEvent)
        assert isinstance(self.classInitialized, ClassEvent)
        assert isinstance(self.classInitialized, Event)
        assert isinstance(self.classInitialized, MainClass)
        assert isinstance(self.classInitialized, Exception)

        assert self.classInitialized.id == 1
        assert self.classInitialized.targetId == 42
        assert self.classInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classInitialized.targetClassName == "TestTargetClass"
        assert self.classInitialized.targetClassId == 10
        assert self.classInitialized.targetClassCode == 0x100
        assert self.classInitialized.eventType == "classLifeCycleEvent"
        assert self.classInitialized.event == "class initialized"
        assert self.classInitialized.classType == "ClassInitialized"
        assert self.classInitialized.className == "ClassInitialized"
        assert self.classInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassInitialized = ClassInitialized(readOnly=False)
        assert defaultClassInitialized.id == 0
        assert defaultClassInitialized.targetId == 0
        assert defaultClassInitialized.targetClassUuid == ""
        assert defaultClassInitialized.eventType == "classLifeCycleEvent"
        assert defaultClassInitialized.event == "class initialized"
        assert defaultClassInitialized.classType == "ClassInitialized"
        assert defaultClassInitialized.className == "ClassInitialized"
        assert defaultClassInitialized.isConform == True

        with self.assertRaises(ClassInitialized):
            raise defaultClassInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassInitialized
        with self.assertRaises(ClassEvent):
            raise defaultClassInitialized
        with self.assertRaises(Event):
            raise defaultClassInitialized

        with self.assertRaises(TypeError):
            ClassInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            ClassInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classInitialized.to_dict()
        createdEvent = ClassInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classInitialized.to_json()
        createdEvent = ClassInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classInitialized.id
        assert createdEvent.targetId == self.classInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classInitialized.to_bytes()
        createdEvent = ClassInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classInitialized.id
        assert createdEvent.targetId == self.classInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassInitialized(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassInitialized_identity",
            description="instance of class initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class initialized event_identity",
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
                ClassInitialized.__init_from_dict__(instance.to_dict()),
                ClassInitialized.__init_from_json__(instance.to_json()),
                ClassInitialized.__init_from_bytes__(instance.to_bytes())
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
