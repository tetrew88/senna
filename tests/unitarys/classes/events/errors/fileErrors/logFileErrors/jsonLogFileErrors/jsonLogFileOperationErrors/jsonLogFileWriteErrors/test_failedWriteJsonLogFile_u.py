"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedWriteJsonLogFile import *

class Test_failedWriteJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedWriteJsonLogFile

            attribute:
                failedWriteJsonLogFile: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedWriteJsonLogFile = FailedWriteJsonLogFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileWriteError",
            event="failed write json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedWriteJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedWriteJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedWriteJsonLogFile, FailedWriteJsonLogFile)
        assert isinstance(self.failedWriteJsonLogFile, FileWriteError)
        assert isinstance(self.failedWriteJsonLogFile, FileWriteEvent)
        assert isinstance(self.failedWriteJsonLogFile, FileOperationError)
        assert isinstance(self.failedWriteJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedWriteJsonLogFile, ClassError)
        assert isinstance(self.failedWriteJsonLogFile, ClassEvent)
        assert isinstance(self.failedWriteJsonLogFile, Error)
        assert isinstance(self.failedWriteJsonLogFile, Event)
        assert isinstance(self.failedWriteJsonLogFile, MainClass)
        assert isinstance(self.failedWriteJsonLogFile, Exception)

        assert self.failedWriteJsonLogFile.id == 1
        assert self.failedWriteJsonLogFile.targetFilePath == "data/report.log"
        assert self.failedWriteJsonLogFile.fileAction == "write"
        assert self.failedWriteJsonLogFile.targetId == 42
        assert self.failedWriteJsonLogFile.eventType == "jsonLogFileWriteError"
        assert self.failedWriteJsonLogFile.event == "failed write json log file"
        assert self.failedWriteJsonLogFile.eventCode == 500
        assert self.failedWriteJsonLogFile.classType == "FailedWriteJsonLogFile"
        assert self.failedWriteJsonLogFile.className == "FailedWriteJsonLogFile"
        assert self.failedWriteJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedWriteJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileWriteError"
        assert defaultErr.event == "failed write json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedWriteJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedWriteJsonLogFile):
            raise defaultErr
        with self.assertRaises(FileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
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
            FailedWriteJsonLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedWriteJsonLogFile.to_dict()
        createdError = FailedWriteJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedWriteJsonLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "jsonLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedWriteJsonLogFile.to_json()
        createdError = FailedWriteJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedWriteJsonLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedWriteJsonLogFile.to_bytes()
        createdError = FailedWriteJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedWriteJsonLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedWriteJsonLogFile.set_target_from_file, self.failedWriteJsonLogFile.set_target_from_instance):
            self.failedWriteJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonLogFile.targetId == 55
            assert self.failedWriteJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonLogFile.targetClassName == "CustomFile"
            assert self.failedWriteJsonLogFile.targetClassId == 12
            assert self.failedWriteJsonLogFile.targetClassCode == 0x120
            assert self.failedWriteJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedWriteJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedWriteJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedWriteJsonLogFile.lock()
        assert self.failedWriteJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedWriteJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedWriteJsonLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedWriteJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedWriteJsonLogFile.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedWriteJsonLogFile.targetFileSize == 88
        assert self.failedWriteJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedWriteJsonLogFile.targetFileName == "updated.log"
        assert self.failedWriteJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedWriteJsonLogFile.targetId == 43
        assert self.failedWriteJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedWriteJsonLogFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of failed write json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed write json log file error_identity",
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
                FailedWriteJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedWriteJsonLogFile.__init_from_json__(instance.to_json()),
                FailedWriteJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedWriteJsonLogFile, FileEvent)
        assert isinstance(self.failedWriteJsonLogFile, FileError)
        assert isinstance(self.failedWriteJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedWriteJsonLogFile, FileOperationError)
        assert isinstance(self.failedWriteJsonLogFile, FileWriteEvent)
        assert isinstance(self.failedWriteJsonLogFile, FileWriteError)
        assert isinstance(self.failedWriteJsonLogFile, FailedWriteFile)
        assert isinstance(self.failedWriteJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedWriteJsonLogFile, JsonFileError)
        assert isinstance(self.failedWriteJsonLogFile, JsonFileOperationError)
        assert isinstance(self.failedWriteJsonLogFile, JsonFileWriteError)
        assert isinstance(self.failedWriteJsonLogFile, FailedWriteJsonFile)
        assert isinstance(self.failedWriteJsonLogFile, LogFileEvent)
        assert isinstance(self.failedWriteJsonLogFile, LogFileError)
        assert isinstance(self.failedWriteJsonLogFile, LogFileOperationError)
        assert isinstance(self.failedWriteJsonLogFile, LogFileWriteError)
        assert isinstance(self.failedWriteJsonLogFile, FailedWriteLogFile)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileOperationError)
        assert isinstance(self.failedWriteJsonLogFile, JsonLogFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedWriteJsonLogFile.set_target_from_file, self.failedWriteJsonLogFile.set_target_from_instance):
            self.failedWriteJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonLogFile.targetJsonIsValid == True
            assert self.failedWriteJsonLogFile.targetJsonRootType == "lines"
            assert self.failedWriteJsonLogFile.targetJsonLength == 2

            checksum = self.failedWriteJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedWriteJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedWriteJsonLogFile, attrName, newValue)
            assert getattr(self.failedWriteJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteJsonLogFile, attrName, badValue)

            assert getattr(self.failedWriteJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedWriteJsonLogFile, attrName)
            assert getattr(self.failedWriteJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteJsonLogFile.check_attributes_conformity() == False
            assert self.failedWriteJsonLogFile.to_dict() == {}
            assert str(self.failedWriteJsonLogFile) == "class not conform"

            setattr(self.failedWriteJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedWriteJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedWriteJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedWriteJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedWriteJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteJsonLogFile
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

        for setTarget in (self.failedWriteJsonLogFile.set_target_from_file, self.failedWriteJsonLogFile.set_target_from_instance):
            self.failedWriteJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonLogFile.targetLogIsValid == True
            assert self.failedWriteJsonLogFile.targetLogEntryCount == 2
            assert self.failedWriteJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedWriteJsonLogFile.targetLogIsValid == False
            assert self.failedWriteJsonLogFile.targetLogEntryCount == 2
            assert self.failedWriteJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedWriteJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedWriteJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedWriteJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedWriteJsonLogFile, attrName, newValue)
            assert getattr(self.failedWriteJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteJsonLogFile, attrName, badValue)

            assert getattr(self.failedWriteJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedWriteJsonLogFile, attrName)
            assert getattr(self.failedWriteJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteJsonLogFile.check_attributes_conformity() == False
            assert self.failedWriteJsonLogFile.to_dict() == {}
            assert str(self.failedWriteJsonLogFile) == "class not conform"

            setattr(self.failedWriteJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedWriteJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedWriteJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedWriteJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedWriteJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedWriteJsonLogFile.to_dict()
        checksum = self.failedWriteJsonLogFile.checksum

        assert self.failedWriteJsonLogFile.update("not_a_dict") == False
        assert self.failedWriteJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedWriteJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedWriteJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedWriteJsonLogFile.checksum == checksum

        with mock.patch.object(FailedWriteJsonFile, "to_dict", return_value=False):
            assert self.failedWriteJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedWriteJsonFile, "from_dict", return_value=False):
            assert self.failedWriteJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedWriteJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedWriteJsonLogFile.check_attributes_conformity() == False

        self.failedWriteJsonLogFile.lock()
        assert self.failedWriteJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedWriteJsonLogFile.from_dict(data) == False