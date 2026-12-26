"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedCheckClassChecksum import *

class Test_failedCheckClassChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckClassChecksum

            attribute:
                failedCheckClassChecksum: class to test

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
        self.failedCheckClassChecksum = FailedCheckClassChecksum(
            id=1,
            accessorName="testVerifier",
            accessType="verify",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="failed check class checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckClassChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckClassChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckClassChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckClassChecksum, FailedCheckClassChecksum)
        assert isinstance(self.failedCheckClassChecksum, ClassAccessError)
        assert isinstance(self.failedCheckClassChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckClassChecksum, ClassError)
        assert isinstance(self.failedCheckClassChecksum, ClassEvent)
        assert isinstance(self.failedCheckClassChecksum, Error)
        assert isinstance(self.failedCheckClassChecksum, Event)
        assert isinstance(self.failedCheckClassChecksum, MainClass)
        assert isinstance(self.failedCheckClassChecksum, Exception)

        assert self.failedCheckClassChecksum.id == 1
        assert self.failedCheckClassChecksum.accessorName == "testVerifier"
        assert self.failedCheckClassChecksum.accessType == "verify"
        assert self.failedCheckClassChecksum.targetId == 42
        assert self.failedCheckClassChecksum.eventType == "classAccessError"
        assert self.failedCheckClassChecksum.event == "failed check class checksum"
        assert self.failedCheckClassChecksum.eventCode == 500
        assert self.failedCheckClassChecksum.classType == "FailedCheckClassChecksum"
        assert self.failedCheckClassChecksum.className == "FailedCheckClassChecksum"
        assert self.failedCheckClassChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckClassChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "failed check class checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckClassChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckClassChecksum):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedCheckClassChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckClassChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckClassChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckClassChecksum.to_dict()
        createdError = FailedCheckClassChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testVerifier"
        assert createdError.accessType == "verify"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_dict__({"accessorName": "testVerifier"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckClassChecksum.to_json()
        createdError = FailedCheckClassChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_json__(json.dumps({"accessorName": "testVerifier"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckClassChecksum.to_bytes()
        createdError = FailedCheckClassChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_bytes__(json.dumps({"accessorName": "testVerifier"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckClassChecksum(
            accessorName="_identity",
            accessType="verify_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classAccessError_identity",
            event="failed check class checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckClassChecksum_identity",
            description="instance of failed check class checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckClassChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check class checksum error_identity",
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
                FailedCheckClassChecksum.__init_from_dict__(instance.to_dict()),
                FailedCheckClassChecksum.__init_from_json__(instance.to_json()),
                FailedCheckClassChecksum.__init_from_bytes__(instance.to_bytes())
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
