"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFileChecksum import *

class Test_invalidJsonLogFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidJsonLogFileChecksum

            attribute:
                invalidJsonLogFileChecksum: class to test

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
        self.invalidJsonLogFileChecksum = InvalidJsonLogFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileAccessError",
            event="invalid json log file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidJsonLogFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonLogFileChecksum",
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
        assert isinstance(self.invalidJsonLogFileChecksum, InvalidJsonLogFileChecksum)
        assert isinstance(self.invalidJsonLogFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonLogFileChecksum, ClassAccessError)
        assert isinstance(self.invalidJsonLogFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, ClassError)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, ClassEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, Error)
        assert isinstance(self.invalidJsonLogFileChecksum, Event)
        assert isinstance(self.invalidJsonLogFileChecksum, MainClass)
        assert isinstance(self.invalidJsonLogFileChecksum, Exception)

        assert self.invalidJsonLogFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidJsonLogFileChecksum.actualChecksum == "b" * 64
        assert self.invalidJsonLogFileChecksum.accessType == "verify"
        assert self.invalidJsonLogFileChecksum.eventType == "jsonLogFileAccessError"
        assert self.invalidJsonLogFileChecksum.eventCode == 422
        assert self.invalidJsonLogFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonLogFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "jsonLogFileAccessError"
        assert defaultErr.event == "invalid json log file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonLogFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidJsonLogFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidJsonLogFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonLogFileChecksum.expectedChecksum = 123

        self.invalidJsonLogFileChecksum.actualChecksum = "d" * 64
        assert self.invalidJsonLogFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonLogFileChecksum.actualChecksum = 123

        self.invalidJsonLogFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidJsonLogFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidJsonLogFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonLogFileChecksum.to_dict()
        createdError = InvalidJsonLogFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonLogFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidJsonLogFileChecksum.__init_from_json__(self.invalidJsonLogFileChecksum.to_json())
        assert isinstance(createdError, InvalidJsonLogFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidJsonLogFileChecksum.__init_from_bytes__(self.invalidJsonLogFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidJsonLogFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidJsonLogFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidJsonLogFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == True

        target = JsonLogFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidJsonLogFileChecksum.targetId == 99
        assert self.invalidJsonLogFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidJsonLogFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidJsonLogFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidJsonLogFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidJsonLogFileChecksum.actualChecksum == "2" * 64

        assert self.invalidJsonLogFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidJsonLogFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidJsonLogFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidJsonLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidJsonLogFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidJsonLogFileChecksum)
        self.invalidJsonLogFileChecksum._expectedChecksum = 123
        assert str(self.invalidJsonLogFileChecksum) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidJsonLogFileChecksum.set_target_from_file, self.invalidJsonLogFileChecksum.set_target_from_instance):
            self.invalidJsonLogFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileChecksum.targetId == 55
            assert self.invalidJsonLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileChecksum.targetClassName == "CustomFile"
            assert self.invalidJsonLogFileChecksum.targetClassId == 12
            assert self.invalidJsonLogFileChecksum.targetClassCode == 0x120
            assert self.invalidJsonLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidJsonLogFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonLogFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonLogFileChecksum.targetId == 55
            assert self.invalidJsonLogFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidJsonLogFileChecksum.lock()
        assert self.invalidJsonLogFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidJsonLogFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonLogFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonLogFileChecksum.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.invalidJsonLogFileChecksum.targetFilePath == "data/updated.log"
        assert self.invalidJsonLogFileChecksum.targetFileName == "updated.log"
        assert self.invalidJsonLogFileChecksum.targetFileSize == 88
        assert self.invalidJsonLogFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonLogFileChecksum.targetId == 43
        assert self.invalidJsonLogFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidJsonLogFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidJsonLogFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == False
                assert self.invalidJsonLogFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidJsonLogFileChecksum.to_dict()
        checksum = self.invalidJsonLogFileChecksum.checksum

        assert self.invalidJsonLogFileChecksum.update(False) == False
        assert self.invalidJsonLogFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidJsonLogFileChecksum.from_dict(False) == False

        with patch.object(InvalidJsonFileChecksum, 'from_dict', return_value=False):
            assert self.invalidJsonLogFileChecksum.from_dict(data) == False

        with patch.object(InvalidJsonFileChecksum, 'to_dict', return_value=False):
            assert self.invalidJsonLogFileChecksum.to_dict() == {}

        assert self.invalidJsonLogFileChecksum.checksum == checksum

        self.invalidJsonLogFileChecksum.lock()
        checksum = self.invalidJsonLogFileChecksum.checksum
        assert self.invalidJsonLogFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidJsonLogFileChecksum.from_dict(data) == False
        assert self.invalidJsonLogFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = JsonLogFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidJsonLogFileChecksum.checksum

        assert self.invalidJsonLogFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidJsonLogFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidJsonLogFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidJsonLogFileChecksum.checksum == checksum

        self.invalidJsonLogFileChecksum.lock()
        assert self.invalidJsonLogFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonLogFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="invalid json log file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid json log file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid json log file checksum error_identity",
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
                InvalidJsonLogFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidJsonLogFileChecksum.__init_from_json__(instance.to_json()),
                InvalidJsonLogFileChecksum.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.invalidJsonLogFileChecksum, FileEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, FileError)
        assert isinstance(self.invalidJsonLogFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonLogFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonFileEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonFileError)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonFileAccessError)
        assert isinstance(self.invalidJsonLogFileChecksum, InvalidJsonFileChecksum)
        assert isinstance(self.invalidJsonLogFileChecksum, LogFileEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, LogFileError)
        assert isinstance(self.invalidJsonLogFileChecksum, LogFileAccessError)
        assert isinstance(self.invalidJsonLogFileChecksum, InvalidLogFileChecksum)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFileChecksum, JsonLogFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.invalidJsonLogFileChecksum.set_target_from_file, self.invalidJsonLogFileChecksum.set_target_from_instance):
            self.invalidJsonLogFileChecksum.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileChecksum.targetJsonIsValid == True
            assert self.invalidJsonLogFileChecksum.targetJsonRootType == "lines"
            assert self.invalidJsonLogFileChecksum.targetJsonLength == 2

            checksum = self.invalidJsonLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFileChecksum.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonLogFileChecksum()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFileChecksum, attrName, newValue)
            assert getattr(self.invalidJsonLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFileChecksum, attrName, badValue)

            assert getattr(self.invalidJsonLogFileChecksum, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFileChecksum, attrName)
            assert getattr(self.invalidJsonLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == False
            assert self.invalidJsonLogFileChecksum.to_dict() == {}
            assert str(self.invalidJsonLogFileChecksum) == "class not conform"

            setattr(self.invalidJsonLogFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonLogFileChecksum.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonLogFileChecksum.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFileChecksum
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.invalidJsonLogFileChecksum.set_target_from_file, self.invalidJsonLogFileChecksum.set_target_from_instance):
            self.invalidJsonLogFileChecksum.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileChecksum.targetLogIsValid == True
            assert self.invalidJsonLogFileChecksum.targetLogEntryCount == 2
            assert self.invalidJsonLogFileChecksum.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidJsonLogFileChecksum.targetLogIsValid == False
            assert self.invalidJsonLogFileChecksum.targetLogEntryCount == 2
            assert self.invalidJsonLogFileChecksum.targetLogDamagedLineCount == 1

            checksum = self.invalidJsonLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFileChecksum.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidJsonLogFileChecksum()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileChecksum(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFileChecksum, attrName, newValue)
            assert getattr(self.invalidJsonLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFileChecksum, attrName, badValue)

            assert getattr(self.invalidJsonLogFileChecksum, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFileChecksum, attrName)
            assert getattr(self.invalidJsonLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == False
            assert self.invalidJsonLogFileChecksum.to_dict() == {}
            assert str(self.invalidJsonLogFileChecksum) == "class not conform"

            setattr(self.invalidJsonLogFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidJsonLogFileChecksum.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidJsonLogFileChecksum.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidJsonLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFileChecksum
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.invalidJsonLogFileChecksum.to_dict()
        checksum = self.invalidJsonLogFileChecksum.checksum

        assert self.invalidJsonLogFileChecksum.update("not_a_dict") == False
        assert self.invalidJsonLogFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidJsonLogFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidJsonLogFileChecksum.from_dict({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFileChecksum.checksum == checksum

        with mock.patch.object(InvalidJsonFileChecksum, "to_dict", return_value=False):
            assert self.invalidJsonLogFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidJsonFileChecksum, "from_dict", return_value=False):
            assert self.invalidJsonLogFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidJsonFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonLogFileChecksum.check_attributes_conformity() == False

        self.invalidJsonLogFileChecksum.lock()
        assert self.invalidJsonLogFileChecksum.update({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFileChecksum.from_dict(data) == False