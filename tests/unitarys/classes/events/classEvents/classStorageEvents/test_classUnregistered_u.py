"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *

class Test_classUnregistered_u(unittest.TestCase):
    """
        testing class of the ClassUnregistered

            attribute:
                classUnregistered: class to test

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
        self.classUnregistered = ClassUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnregistered, ClassUnregistered)
        assert isinstance(self.classUnregistered, ClassStorageEvent)
        assert isinstance(self.classUnregistered, ClassEvent)
        assert isinstance(self.classUnregistered, Event)
        assert isinstance(self.classUnregistered, MainClass)
        assert isinstance(self.classUnregistered, Exception)

        assert self.classUnregistered.id == 1
        assert self.classUnregistered.storageName == "memory_registry"
        assert self.classUnregistered.storageAction == "unregister"
        assert self.classUnregistered.targetId == 42
        assert self.classUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.classUnregistered.eventType == "classStorageEvent"
        assert self.classUnregistered.event == "class unregistered"
        assert self.classUnregistered.classType == "ClassUnregistered"
        assert self.classUnregistered.className == "ClassUnregistered"
        assert self.classUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class unregistered"
        assert defaultEvt.classType == "ClassUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassUnregistered):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            ClassUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            ClassUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUnregistered.to_dict()
        createdEvent = ClassUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUnregistered.to_json()
        createdEvent = ClassUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUnregistered.to_bytes()
        createdEvent = ClassUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassUnregistered(
            storageName="_identity",
            storageAction="unregister_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStorageEvent_identity",
            event="class unregistered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassUnregistered_identity",
            description="instance of class unregistered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassUnregistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class unregistered event_identity",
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
                ClassUnregistered.__init_from_dict__(instance.to_dict()),
                ClassUnregistered.__init_from_json__(instance.to_json()),
                ClassUnregistered.__init_from_bytes__(instance.to_bytes())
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
