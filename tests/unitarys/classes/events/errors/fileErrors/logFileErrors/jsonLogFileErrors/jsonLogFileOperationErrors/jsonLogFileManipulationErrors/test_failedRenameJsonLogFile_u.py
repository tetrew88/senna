"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRenameJsonLogFile import *

class Test_failedRenameJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedRenameJsonLogFile

            attribute:
                failedRenameJsonLogFile: class to test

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
        self.failedRenameJsonLogFile = FailedRenameJsonLogFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="rename",
            destinationPath="data/archive/report.log",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileManipulationError",
            event="failed rename json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRenameJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRenameJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRenameFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRenameJsonLogFile, FailedRenameJsonLogFile)
        assert isinstance(self.failedRenameJsonLogFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonLogFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonLogFile, FileOperationError)
        assert isinstance(self.failedRenameJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedRenameJsonLogFile, ClassError)
        assert isinstance(self.failedRenameJsonLogFile, ClassEvent)
        assert isinstance(self.failedRenameJsonLogFile, Error)
        assert isinstance(self.failedRenameJsonLogFile, Event)
        assert isinstance(self.failedRenameJsonLogFile, MainClass)
        assert isinstance(self.failedRenameJsonLogFile, Exception)

        assert self.failedRenameJsonLogFile.id == 1
        assert self.failedRenameJsonLogFile.targetFilePath == "data/report.log"
        assert self.failedRenameJsonLogFile.fileAction == "rename"
        assert self.failedRenameJsonLogFile.destinationPath == "data/archive/report.log"
        assert self.failedRenameJsonLogFile.targetId == 42
        assert self.failedRenameJsonLogFile.eventType == "jsonLogFileManipulationError"
        assert self.failedRenameJsonLogFile.event == "failed rename json log file"
        assert self.failedRenameJsonLogFile.eventCode == 500
        assert self.failedRenameJsonLogFile.classType == "FailedRenameJsonLogFile"
        assert self.failedRenameJsonLogFile.className == "FailedRenameJsonLogFile"
        assert self.failedRenameJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRenameJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rename"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileManipulationError"
        assert defaultErr.event == "failed rename json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRenameJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRenameJsonLogFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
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
            FailedRenameJsonLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRenameJsonLogFile.to_dict()
        createdError = FailedRenameJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRenameJsonLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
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
        assert createdError.fileAction == "rename"
        assert createdError.destinationPath == "data/archive/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRenameJsonLogFile.to_json()
        createdError = FailedRenameJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRenameJsonLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRenameJsonLogFile.to_bytes()
        createdError = FailedRenameJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRenameJsonLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRenameJsonLogFile.set_target_from_file, self.failedRenameJsonLogFile.set_target_from_instance):
            self.failedRenameJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonLogFile.targetId == 55
            assert self.failedRenameJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonLogFile.targetClassName == "CustomFile"
            assert self.failedRenameJsonLogFile.targetClassId == 12
            assert self.failedRenameJsonLogFile.targetClassCode == 0x120
            assert self.failedRenameJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedRenameJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedRenameJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRenameJsonLogFile.lock()
        assert self.failedRenameJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedRenameJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRenameJsonLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRenameJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRenameJsonLogFile.update({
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
        assert self.failedRenameJsonLogFile.targetFileSize == 88
        assert self.failedRenameJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedRenameJsonLogFile.targetFileName == "updated.log"
        assert self.failedRenameJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRenameJsonLogFile.targetId == 43
        assert self.failedRenameJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameJsonLogFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="failed rename file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFile_identity",
            description="instance of failed rename json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename json log file error_identity",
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
                FailedRenameJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedRenameJsonLogFile.__init_from_json__(instance.to_json()),
                FailedRenameJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRenameJsonLogFile, FileEvent)
        assert isinstance(self.failedRenameJsonLogFile, FileError)
        assert isinstance(self.failedRenameJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonLogFile, FileOperationError)
        assert isinstance(self.failedRenameJsonLogFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonLogFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonLogFile, FailedRenameFile)
        assert isinstance(self.failedRenameJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedRenameJsonLogFile, JsonFileError)
        assert isinstance(self.failedRenameJsonLogFile, JsonFileOperationError)
        assert isinstance(self.failedRenameJsonLogFile, JsonFileManipulationError)
        assert isinstance(self.failedRenameJsonLogFile, FailedRenameJsonFile)
        assert isinstance(self.failedRenameJsonLogFile, LogFileEvent)
        assert isinstance(self.failedRenameJsonLogFile, LogFileError)
        assert isinstance(self.failedRenameJsonLogFile, LogFileOperationError)
        assert isinstance(self.failedRenameJsonLogFile, LogFileManipulationError)
        assert isinstance(self.failedRenameJsonLogFile, FailedRenameLogFile)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileOperationError)
        assert isinstance(self.failedRenameJsonLogFile, JsonLogFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedRenameJsonLogFile.set_target_from_file, self.failedRenameJsonLogFile.set_target_from_instance):
            self.failedRenameJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonLogFile.targetJsonIsValid == True
            assert self.failedRenameJsonLogFile.targetJsonRootType == "lines"
            assert self.failedRenameJsonLogFile.targetJsonLength == 2

            checksum = self.failedRenameJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRenameJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRenameJsonLogFile, attrName, newValue)
            assert getattr(self.failedRenameJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameJsonLogFile, attrName, badValue)

            assert getattr(self.failedRenameJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRenameJsonLogFile, attrName)
            assert getattr(self.failedRenameJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameJsonLogFile.check_attributes_conformity() == False
            assert self.failedRenameJsonLogFile.to_dict() == {}
            assert str(self.failedRenameJsonLogFile) == "class not conform"

            setattr(self.failedRenameJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedRenameJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRenameJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRenameJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRenameJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameJsonLogFile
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

        for setTarget in (self.failedRenameJsonLogFile.set_target_from_file, self.failedRenameJsonLogFile.set_target_from_instance):
            self.failedRenameJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonLogFile.targetLogIsValid == True
            assert self.failedRenameJsonLogFile.targetLogEntryCount == 2
            assert self.failedRenameJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedRenameJsonLogFile.targetLogIsValid == False
            assert self.failedRenameJsonLogFile.targetLogEntryCount == 2
            assert self.failedRenameJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedRenameJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedRenameJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedRenameJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedRenameJsonLogFile, attrName, newValue)
            assert getattr(self.failedRenameJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameJsonLogFile, attrName, badValue)

            assert getattr(self.failedRenameJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedRenameJsonLogFile, attrName)
            assert getattr(self.failedRenameJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameJsonLogFile.check_attributes_conformity() == False
            assert self.failedRenameJsonLogFile.to_dict() == {}
            assert str(self.failedRenameJsonLogFile) == "class not conform"

            setattr(self.failedRenameJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedRenameJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedRenameJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedRenameJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedRenameJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedRenameJsonLogFile.to_dict()
        checksum = self.failedRenameJsonLogFile.checksum

        assert self.failedRenameJsonLogFile.update("not_a_dict") == False
        assert self.failedRenameJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedRenameJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedRenameJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedRenameJsonLogFile.checksum == checksum

        with mock.patch.object(FailedRenameJsonFile, "to_dict", return_value=False):
            assert self.failedRenameJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedRenameJsonFile, "from_dict", return_value=False):
            assert self.failedRenameJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedRenameJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedRenameJsonLogFile.check_attributes_conformity() == False

        self.failedRenameJsonLogFile.lock()
        assert self.failedRenameJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedRenameJsonLogFile.from_dict(data) == False