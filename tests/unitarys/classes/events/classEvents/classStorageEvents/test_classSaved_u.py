"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classSaved import *

class Test_classSaved_u(unittest.TestCase):
    """
        testing class of the ClassSaved

            attribute:
                classSaved: class to test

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
        self.classSaved = ClassSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSaved, ClassSaved)
        assert isinstance(self.classSaved, ClassStorageEvent)
        assert isinstance(self.classSaved, ClassEvent)
        assert isinstance(self.classSaved, Event)
        assert isinstance(self.classSaved, MainClass)
        assert isinstance(self.classSaved, Exception)

        assert self.classSaved.id == 1
        assert self.classSaved.storageName == "sqlite_store"
        assert self.classSaved.storageAction == "save"
        assert self.classSaved.targetId == 42
        assert self.classSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.classSaved.eventType == "classStorageEvent"
        assert self.classSaved.event == "class saved"
        assert self.classSaved.classType == "ClassSaved"
        assert self.classSaved.className == "ClassSaved"
        assert self.classSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class saved"
        assert defaultEvt.classType == "ClassSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassSaved):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassSaved(storageName=123)
        with self.assertRaises(TypeError):
            ClassSaved(storageAction=123)
        with self.assertRaises(TypeError):
            ClassSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSaved.to_dict()
        createdEvent = ClassSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSaved.to_json()
        createdEvent = ClassSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSaved.to_bytes()
        createdEvent = ClassSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassSaved(
            storageName="_identity",
            storageAction="save_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStorageEvent_identity",
            event="class saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassSaved_identity",
            description="instance of class saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class saved event_identity",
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
                ClassSaved.__init_from_dict__(instance.to_dict()),
                ClassSaved.__init_from_json__(instance.to_json()),
                ClassSaved.__init_from_bytes__(instance.to_bytes())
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
