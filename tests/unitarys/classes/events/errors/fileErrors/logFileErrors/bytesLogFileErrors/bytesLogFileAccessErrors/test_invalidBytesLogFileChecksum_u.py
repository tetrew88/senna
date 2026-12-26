"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFileChecksum import *

class Test_invalidBytesLogFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidBytesLogFileChecksum

            attribute:
                invalidBytesLogFileChecksum: class to test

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
        self.invalidBytesLogFileChecksum = InvalidBytesLogFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileAccessError",
            event="invalid bytes log file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidBytesLogFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidBytesLogFileChecksum",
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
        assert isinstance(self.invalidBytesLogFileChecksum, InvalidBytesLogFileChecksum)
        assert isinstance(self.invalidBytesLogFileChecksum, FileAccessError)
        assert isinstance(self.invalidBytesLogFileChecksum, ClassAccessError)
        assert isinstance(self.invalidBytesLogFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, ClassError)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesLogFileError)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesLogFileEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, ClassEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, Error)
        assert isinstance(self.invalidBytesLogFileChecksum, Event)
        assert isinstance(self.invalidBytesLogFileChecksum, MainClass)
        assert isinstance(self.invalidBytesLogFileChecksum, Exception)

        assert self.invalidBytesLogFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidBytesLogFileChecksum.actualChecksum == "b" * 64
        assert self.invalidBytesLogFileChecksum.accessType == "verify"
        assert self.invalidBytesLogFileChecksum.eventType == "bytesLogFileAccessError"
        assert self.invalidBytesLogFileChecksum.eventCode == 422
        assert self.invalidBytesLogFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidBytesLogFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "bytesLogFileAccessError"
        assert defaultErr.event == "invalid bytes log file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidBytesLogFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidBytesLogFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidBytesLogFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidBytesLogFileChecksum.expectedChecksum = 123

        self.invalidBytesLogFileChecksum.actualChecksum = "d" * 64
        assert self.invalidBytesLogFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidBytesLogFileChecksum.actualChecksum = 123

        self.invalidBytesLogFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidBytesLogFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidBytesLogFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidBytesLogFileChecksum.to_dict()
        createdError = InvalidBytesLogFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidBytesLogFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidBytesLogFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidBytesLogFileChecksum.__init_from_json__(self.invalidBytesLogFileChecksum.to_json())
        assert isinstance(createdError, InvalidBytesLogFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidBytesLogFileChecksum.__init_from_bytes__(self.invalidBytesLogFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidBytesLogFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidBytesLogFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidBytesLogFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == True

        target = BytesLogFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidBytesLogFileChecksum.targetId == 99
        assert self.invalidBytesLogFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidBytesLogFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidBytesLogFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidBytesLogFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidBytesLogFileChecksum.actualChecksum == "2" * 64

        assert self.invalidBytesLogFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidBytesLogFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidBytesLogFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidBytesLogFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidBytesLogFileChecksum)
        self.invalidBytesLogFileChecksum._expectedChecksum = 123
        assert str(self.invalidBytesLogFileChecksum) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidBytesLogFileChecksum.set_target_from_file, self.invalidBytesLogFileChecksum.set_target_from_instance):
            self.invalidBytesLogFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileChecksum.targetId == 55
            assert self.invalidBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileChecksum.targetClassName == "CustomFile"
            assert self.invalidBytesLogFileChecksum.targetClassId == 12
            assert self.invalidBytesLogFileChecksum.targetClassCode == 0x120
            assert self.invalidBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidBytesLogFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidBytesLogFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidBytesLogFileChecksum.targetId == 55
            assert self.invalidBytesLogFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidBytesLogFileChecksum.lock()
        assert self.invalidBytesLogFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidBytesLogFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidBytesLogFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidBytesLogFileChecksum.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidBytesLogFileChecksum.targetFilePath == "data/updated.log"
        assert self.invalidBytesLogFileChecksum.targetFileName == "updated.log"
        assert self.invalidBytesLogFileChecksum.targetFileSize == 88
        assert self.invalidBytesLogFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidBytesLogFileChecksum.targetId == 43
        assert self.invalidBytesLogFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidBytesLogFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidBytesLogFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == False
                assert self.invalidBytesLogFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidBytesLogFileChecksum.to_dict()
        checksum = self.invalidBytesLogFileChecksum.checksum

        assert self.invalidBytesLogFileChecksum.update(False) == False
        assert self.invalidBytesLogFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidBytesLogFileChecksum.from_dict(False) == False

        with patch.object(InvalidBytesFileChecksum, 'from_dict', return_value=False):
            assert self.invalidBytesLogFileChecksum.from_dict(data) == False

        with patch.object(InvalidBytesFileChecksum, 'to_dict', return_value=False):
            assert self.invalidBytesLogFileChecksum.to_dict() == {}

        assert self.invalidBytesLogFileChecksum.checksum == checksum

        self.invalidBytesLogFileChecksum.lock()
        checksum = self.invalidBytesLogFileChecksum.checksum
        assert self.invalidBytesLogFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidBytesLogFileChecksum.from_dict(data) == False
        assert self.invalidBytesLogFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = BytesLogFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidBytesLogFileChecksum.checksum

        assert self.invalidBytesLogFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidBytesLogFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidBytesLogFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidBytesLogFileChecksum.checksum == checksum

        self.invalidBytesLogFileChecksum.lock()
        assert self.invalidBytesLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesLogFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="invalid bytes log file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid bytes log file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid bytes log file checksum error_identity",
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
                InvalidBytesLogFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidBytesLogFileChecksum.__init_from_json__(instance.to_json()),
                InvalidBytesLogFileChecksum.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.invalidBytesLogFileChecksum, FileEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, FileError)
        assert isinstance(self.invalidBytesLogFileChecksum, FileAccessError)
        assert isinstance(self.invalidBytesLogFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesFileEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesFileError)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesFileAccessError)
        assert isinstance(self.invalidBytesLogFileChecksum, InvalidBytesFileChecksum)
        assert isinstance(self.invalidBytesLogFileChecksum, LogFileEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, LogFileError)
        assert isinstance(self.invalidBytesLogFileChecksum, LogFileAccessError)
        assert isinstance(self.invalidBytesLogFileChecksum, InvalidLogFileChecksum)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesLogFileEvent)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesLogFileError)
        assert isinstance(self.invalidBytesLogFileChecksum, BytesLogFileAccessError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.invalidBytesLogFileChecksum.set_target_from_file, self.invalidBytesLogFileChecksum.set_target_from_instance):
            self.invalidBytesLogFileChecksum.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileChecksum.targetBytesIsAnalyzed == True
            assert self.invalidBytesLogFileChecksum.targetBytesFormat == "png"
            assert self.invalidBytesLogFileChecksum.targetBytesIsBinary == True

            checksum = self.invalidBytesLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesLogFileChecksum.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = InvalidBytesLogFileChecksum()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesLogFileChecksum, attrName, newValue)
            assert getattr(self.invalidBytesLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesLogFileChecksum, attrName, badValue)

            assert getattr(self.invalidBytesLogFileChecksum, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesLogFileChecksum, attrName)
            assert getattr(self.invalidBytesLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == False
            assert self.invalidBytesLogFileChecksum.to_dict() == {}
            assert str(self.invalidBytesLogFileChecksum) == "class not conform"

            setattr(self.invalidBytesLogFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.invalidBytesLogFileChecksum.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.invalidBytesLogFileChecksum.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = InvalidBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesLogFileChecksum
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.invalidBytesLogFileChecksum.set_target_from_file, self.invalidBytesLogFileChecksum.set_target_from_instance):
            self.invalidBytesLogFileChecksum.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileChecksum.targetLogIsValid == True
            assert self.invalidBytesLogFileChecksum.targetLogEntryCount == 2
            assert self.invalidBytesLogFileChecksum.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidBytesLogFileChecksum.targetLogIsValid == False
            assert self.invalidBytesLogFileChecksum.targetLogEntryCount == 2
            assert self.invalidBytesLogFileChecksum.targetLogDamagedLineCount == 1

            checksum = self.invalidBytesLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesLogFileChecksum.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidBytesLogFileChecksum()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileChecksum(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidBytesLogFileChecksum, attrName, newValue)
            assert getattr(self.invalidBytesLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesLogFileChecksum, attrName, badValue)

            assert getattr(self.invalidBytesLogFileChecksum, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidBytesLogFileChecksum, attrName)
            assert getattr(self.invalidBytesLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == False
            assert self.invalidBytesLogFileChecksum.to_dict() == {}
            assert str(self.invalidBytesLogFileChecksum) == "class not conform"

            setattr(self.invalidBytesLogFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidBytesLogFileChecksum.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidBytesLogFileChecksum.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesLogFileChecksum
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.invalidBytesLogFileChecksum.to_dict()
        checksum = self.invalidBytesLogFileChecksum.checksum

        assert self.invalidBytesLogFileChecksum.update("not_a_dict") == False
        assert self.invalidBytesLogFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidBytesLogFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidBytesLogFileChecksum.from_dict({"targetLogIsValid": False}) == False
        assert self.invalidBytesLogFileChecksum.checksum == checksum

        with mock.patch.object(InvalidBytesFileChecksum, "to_dict", return_value=False):
            assert self.invalidBytesLogFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidBytesFileChecksum, "from_dict", return_value=False):
            assert self.invalidBytesLogFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidBytesFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidBytesLogFileChecksum.check_attributes_conformity() == False

        self.invalidBytesLogFileChecksum.lock()
        assert self.invalidBytesLogFileChecksum.update({"targetLogIsValid": False}) == False
        assert self.invalidBytesLogFileChecksum.from_dict(data) == False