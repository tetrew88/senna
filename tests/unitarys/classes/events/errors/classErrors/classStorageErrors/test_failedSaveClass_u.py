"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedSaveClass import *

class Test_failedSaveClass_u(unittest.TestCase):
    """
        testing class of the FailedSaveClass

            attribute:
                failedSaveClass: class to test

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
        self.failedSaveClass = FailedSaveClass(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageError",
            event="failed save class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSaveClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSaveClass, FailedSaveClass)
        assert isinstance(self.failedSaveClass, ClassStorageError)
        assert isinstance(self.failedSaveClass, ClassStorageEvent)
        assert isinstance(self.failedSaveClass, ClassError)
        assert isinstance(self.failedSaveClass, ClassEvent)
        assert isinstance(self.failedSaveClass, Error)
        assert isinstance(self.failedSaveClass, Event)
        assert isinstance(self.failedSaveClass, MainClass)
        assert isinstance(self.failedSaveClass, Exception)

        assert self.failedSaveClass.id == 1
        assert self.failedSaveClass.storageName == "local_sqlite"
        assert self.failedSaveClass.storageAction == "save"
        assert self.failedSaveClass.targetId == 42
        assert self.failedSaveClass.eventType == "classStorageError"
        assert self.failedSaveClass.event == "failed save class"
        assert self.failedSaveClass.eventCode == 500
        assert self.failedSaveClass.classType == "FailedSaveClass"
        assert self.failedSaveClass.className == "FailedSaveClass"
        assert self.failedSaveClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "failed save class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveClass):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedSaveClass(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveClass(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveClass.to_dict()
        createdError = FailedSaveClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveClass.to_json()
        createdError = FailedSaveClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveClass.to_bytes()
        createdError = FailedSaveClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSaveClass(
            storageName="_identity",
            storageAction="save_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStorageError_identity",
            event="failed save class_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSaveClass_identity",
            description="instance of failed save class error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSaveClass_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed save class error_identity",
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
                FailedSaveClass.__init_from_dict__(instance.to_dict()),
                FailedSaveClass.__init_from_json__(instance.to_json()),
                FailedSaveClass.__init_from_bytes__(instance.to_bytes())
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
