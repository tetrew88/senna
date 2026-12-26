"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *

class Test_invalidClassChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidClassChecksum

            attribute:
                invalidClassChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
                        check_attributes_conformity
                    verify methods:
                        verify_instance_checksum
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.invalidClassChecksum = InvalidClassChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="invalid class checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidClassChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidClassChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidClassChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidClassChecksum, InvalidClassChecksum)
        assert isinstance(self.invalidClassChecksum, ClassAccessError)
        assert isinstance(self.invalidClassChecksum, ClassAccessEvent)
        assert isinstance(self.invalidClassChecksum, ClassError)
        assert isinstance(self.invalidClassChecksum, ClassEvent)
        assert isinstance(self.invalidClassChecksum, Error)
        assert isinstance(self.invalidClassChecksum, Event)
        assert isinstance(self.invalidClassChecksum, MainClass)
        assert isinstance(self.invalidClassChecksum, Exception)

        assert self.invalidClassChecksum.expectedChecksum == "a" * 64
        assert self.invalidClassChecksum.actualChecksum == "b" * 64
        assert self.invalidClassChecksum.accessType == "verify"
        assert self.invalidClassChecksum.eventType == "classAccessError"
        assert self.invalidClassChecksum.eventCode == 422
        assert self.invalidClassChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidClassChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "invalid class checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidClassChecksum):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidClassChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidClassChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidClassChecksum.expectedChecksum = "c" * 64
        assert self.invalidClassChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidClassChecksum.expectedChecksum = 123

        self.invalidClassChecksum.actualChecksum = "d" * 64
        assert self.invalidClassChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidClassChecksum.actualChecksum = 123

        self.invalidClassChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidClassChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidClassChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidClassChecksum.to_dict()
        createdError = InvalidClassChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidClassChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidClassChecksum.__init_from_json__(self.invalidClassChecksum.to_json())
        assert isinstance(createdError, InvalidClassChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidClassChecksum.__init_from_bytes__(self.invalidClassChecksum.to_bytes())
        assert isinstance(createdError, InvalidClassChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidClassChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidClassChecksum.check_actualChecksum_conformity() == True
        assert self.invalidClassChecksum.check_attributes_conformity() == True

        target = MainClass(id=99, className="SensorNode", classId=10, classCode=0x100)
        assert self.invalidClassChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidClassChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidClassChecksum.targetId == 99
        assert self.invalidClassChecksum.expectedChecksum == "f" * 64
        assert self.invalidClassChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidClassChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidClassChecksum.expectedChecksum == "1" * 64
        assert self.invalidClassChecksum.actualChecksum == "2" * 64

        assert self.invalidClassChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidClassChecksum.subEvent == "parentUpdated"

        exported = self.invalidClassChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidClassChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidClassChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidClassChecksum)
        self.invalidClassChecksum._expectedChecksum = 123
        assert str(self.invalidClassChecksum) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidClassChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classAccessError_identity",
            event="invalid class checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidClassChecksum_identity",
            description="instance of invalid class checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidClassChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid class checksum error_identity",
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
                InvalidClassChecksum.__init_from_dict__(instance.to_dict()),
                InvalidClassChecksum.__init_from_json__(instance.to_json()),
                InvalidClassChecksum.__init_from_bytes__(instance.to_bytes())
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
