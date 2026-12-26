"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.invalidFileChecksum import *

class Test_invalidFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidFileChecksum

            attribute:
                invalidFileChecksum: class to test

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

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.invalidFileChecksum = InvalidFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileAccessError",
            event="invalid file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidFileChecksum, FileAccessError)
        assert isinstance(self.invalidFileChecksum, ClassAccessError)
        assert isinstance(self.invalidFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidFileChecksum, ClassError)
        assert isinstance(self.invalidFileChecksum, FileError)
        assert isinstance(self.invalidFileChecksum, FileEvent)
        assert isinstance(self.invalidFileChecksum, ClassEvent)
        assert isinstance(self.invalidFileChecksum, Error)
        assert isinstance(self.invalidFileChecksum, Event)
        assert isinstance(self.invalidFileChecksum, MainClass)
        assert isinstance(self.invalidFileChecksum, Exception)

        assert self.invalidFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidFileChecksum.actualChecksum == "b" * 64
        assert self.invalidFileChecksum.accessType == "verify"
        assert self.invalidFileChecksum.eventType == "fileAccessError"
        assert self.invalidFileChecksum.eventCode == 422
        assert self.invalidFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "fileAccessError"
        assert defaultErr.event == "invalid file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidFileChecksum.expectedChecksum = 123

        self.invalidFileChecksum.actualChecksum = "d" * 64
        assert self.invalidFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidFileChecksum.actualChecksum = 123

        self.invalidFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidFileChecksum.to_dict()
        createdError = InvalidFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidFileChecksum.__init_from_json__(self.invalidFileChecksum.to_json())
        assert isinstance(createdError, InvalidFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidFileChecksum.__init_from_bytes__(self.invalidFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidFileChecksum.check_attributes_conformity() == True

        target = File(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidFileChecksum.targetId == 99
        assert self.invalidFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidFileChecksum.actualChecksum == "2" * 64

        assert self.invalidFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidFileChecksum)
        self.invalidFileChecksum._expectedChecksum = 123
        assert str(self.invalidFileChecksum) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidFileChecksum.set_target_from_file, self.invalidFileChecksum.set_target_from_instance):
            self.invalidFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidFileChecksum.targetId == 55
            assert self.invalidFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidFileChecksum.targetClassName == "CustomFile"
            assert self.invalidFileChecksum.targetClassId == 12
            assert self.invalidFileChecksum.targetClassCode == 0x120
            assert self.invalidFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidFileChecksum.targetId == 55
            assert self.invalidFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidFileChecksum.lock()
        assert self.invalidFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidFileChecksum.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidFileChecksum.targetFilePath == "data/updated.txt"
        assert self.invalidFileChecksum.targetFileName == "updated.txt"
        assert self.invalidFileChecksum.targetFileSize == 88
        assert self.invalidFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidFileChecksum.targetId == 43
        assert self.invalidFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidFileChecksum.check_attributes_conformity() == False
                assert self.invalidFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidFileChecksum.to_dict()
        checksum = self.invalidFileChecksum.checksum

        assert self.invalidFileChecksum.update(False) == False
        assert self.invalidFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidFileChecksum.from_dict(False) == False

        with patch.object(FileAccessError, 'from_dict', return_value=False):
            assert self.invalidFileChecksum.from_dict(data) == False

        with patch.object(FileAccessError, 'to_dict', return_value=False):
            assert self.invalidFileChecksum.to_dict() == {}

        assert self.invalidFileChecksum.checksum == checksum

        self.invalidFileChecksum.lock()
        checksum = self.invalidFileChecksum.checksum
        assert self.invalidFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidFileChecksum.from_dict(data) == False
        assert self.invalidFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = File(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidFileChecksum.checksum

        assert self.invalidFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidFileChecksum.checksum == checksum

        self.invalidFileChecksum.lock()
        assert self.invalidFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileAccessError_identity",
            event="invalid file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid file checksum error_identity",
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
                InvalidFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidFileChecksum.__init_from_json__(instance.to_json()),
                InvalidFileChecksum.__init_from_bytes__(instance.to_bytes())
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
