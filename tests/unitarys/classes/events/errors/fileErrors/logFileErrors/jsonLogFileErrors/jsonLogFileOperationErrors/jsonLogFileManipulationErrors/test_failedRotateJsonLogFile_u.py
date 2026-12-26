"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRotateJsonLogFile import *

class Test_failedRotateJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedRotateJsonLogFile

            attribute:
                failedRotateJsonLogFile: class to test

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
        self.failedRotateJsonLogFile = FailedRotateJsonLogFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="rotate",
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
            event="failed rotate json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRotateJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRotateJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRotateLogFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRotateJsonLogFile, FailedRotateJsonLogFile)
        assert isinstance(self.failedRotateJsonLogFile, FileManipulationError)
        assert isinstance(self.failedRotateJsonLogFile, FileManipulationEvent)
        assert isinstance(self.failedRotateJsonLogFile, FileOperationError)
        assert isinstance(self.failedRotateJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedRotateJsonLogFile, ClassError)
        assert isinstance(self.failedRotateJsonLogFile, ClassEvent)
        assert isinstance(self.failedRotateJsonLogFile, Error)
        assert isinstance(self.failedRotateJsonLogFile, Event)
        assert isinstance(self.failedRotateJsonLogFile, MainClass)
        assert isinstance(self.failedRotateJsonLogFile, Exception)

        assert self.failedRotateJsonLogFile.id == 1
        assert self.failedRotateJsonLogFile.targetFilePath == "data/report.log"
        assert self.failedRotateJsonLogFile.fileAction == "rotate"
        assert self.failedRotateJsonLogFile.destinationPath == "data/archive/report.log"
        assert self.failedRotateJsonLogFile.targetId == 42
        assert self.failedRotateJsonLogFile.eventType == "jsonLogFileManipulationError"
        assert self.failedRotateJsonLogFile.event == "failed rotate json log file"
        assert self.failedRotateJsonLogFile.eventCode == 500
        assert self.failedRotateJsonLogFile.classType == "FailedRotateJsonLogFile"
        assert self.failedRotateJsonLogFile.className == "FailedRotateJsonLogFile"
        assert self.failedRotateJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRotateJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rotate"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileManipulationError"
        assert defaultErr.event == "failed rotate json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRotateJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRotateJsonLogFile):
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
            FailedRotateJsonLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRotateJsonLogFile.to_dict()
        createdError = FailedRotateJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRotateJsonLogFile)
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
        assert createdError.fileAction == "rotate"
        assert createdError.destinationPath == "data/archive/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRotateJsonLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRotateJsonLogFile.to_json()
        createdError = FailedRotateJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRotateJsonLogFile)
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
            FailedRotateJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRotateJsonLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRotateJsonLogFile.to_bytes()
        createdError = FailedRotateJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRotateJsonLogFile)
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
            FailedRotateJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRotateJsonLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRotateJsonLogFile.set_target_from_file, self.failedRotateJsonLogFile.set_target_from_instance):
            self.failedRotateJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRotateJsonLogFile.targetId == 55
            assert self.failedRotateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateJsonLogFile.targetClassName == "CustomFile"
            assert self.failedRotateJsonLogFile.targetClassId == 12
            assert self.failedRotateJsonLogFile.targetClassCode == 0x120
            assert self.failedRotateJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedRotateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedRotateJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRotateJsonLogFile.lock()
        assert self.failedRotateJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedRotateJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRotateJsonLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRotateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRotateJsonLogFile.update({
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
        assert self.failedRotateJsonLogFile.targetFileSize == 88
        assert self.failedRotateJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedRotateJsonLogFile.targetFileName == "updated.log"
        assert self.failedRotateJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRotateJsonLogFile.targetId == 43
        assert self.failedRotateJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRotateJsonLogFile(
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
            event="failed rotate log file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRotateLogFile_identity",
            description="instance of failed rotate json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRotateLogFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rotate json log file error_identity",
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
                FailedRotateJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedRotateJsonLogFile.__init_from_json__(instance.to_json()),
                FailedRotateJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRotateJsonLogFile, FileEvent)
        assert isinstance(self.failedRotateJsonLogFile, FileError)
        assert isinstance(self.failedRotateJsonLogFile, FileOperationEvent)
        assert isinstance(self.failedRotateJsonLogFile, FileOperationError)
        assert isinstance(self.failedRotateJsonLogFile, FileManipulationEvent)
        assert isinstance(self.failedRotateJsonLogFile, FileManipulationError)
        assert isinstance(self.failedRotateJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedRotateJsonLogFile, JsonFileError)
        assert isinstance(self.failedRotateJsonLogFile, JsonFileOperationError)
        assert isinstance(self.failedRotateJsonLogFile, JsonFileManipulationError)
        assert isinstance(self.failedRotateJsonLogFile, LogFileEvent)
        assert isinstance(self.failedRotateJsonLogFile, LogFileError)
        assert isinstance(self.failedRotateJsonLogFile, LogFileOperationError)
        assert isinstance(self.failedRotateJsonLogFile, LogFileManipulationError)
        assert isinstance(self.failedRotateJsonLogFile, FailedRotateLogFile)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileOperationError)
        assert isinstance(self.failedRotateJsonLogFile, JsonLogFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedRotateJsonLogFile.set_target_from_file, self.failedRotateJsonLogFile.set_target_from_instance):
            self.failedRotateJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRotateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateJsonLogFile.targetJsonIsValid == True
            assert self.failedRotateJsonLogFile.targetJsonRootType == "lines"
            assert self.failedRotateJsonLogFile.targetJsonLength == 2

            checksum = self.failedRotateJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRotateJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRotateJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRotateJsonLogFile, attrName, newValue)
            assert getattr(self.failedRotateJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRotateJsonLogFile, attrName, badValue)

            assert getattr(self.failedRotateJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRotateJsonLogFile, attrName)
            assert getattr(self.failedRotateJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRotateJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRotateJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRotateJsonLogFile.check_attributes_conformity() == False
            assert self.failedRotateJsonLogFile.to_dict() == {}
            assert str(self.failedRotateJsonLogFile) == "class not conform"

            setattr(self.failedRotateJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedRotateJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRotateJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRotateJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRotateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRotateJsonLogFile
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

        for setTarget in (self.failedRotateJsonLogFile.set_target_from_file, self.failedRotateJsonLogFile.set_target_from_instance):
            self.failedRotateJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRotateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateJsonLogFile.targetLogIsValid == True
            assert self.failedRotateJsonLogFile.targetLogEntryCount == 2
            assert self.failedRotateJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedRotateJsonLogFile.targetLogIsValid == False
            assert self.failedRotateJsonLogFile.targetLogEntryCount == 2
            assert self.failedRotateJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedRotateJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRotateJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedRotateJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedRotateJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedRotateJsonLogFile, attrName, newValue)
            assert getattr(self.failedRotateJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRotateJsonLogFile, attrName, badValue)

            assert getattr(self.failedRotateJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedRotateJsonLogFile, attrName)
            assert getattr(self.failedRotateJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRotateJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRotateJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRotateJsonLogFile.check_attributes_conformity() == False
            assert self.failedRotateJsonLogFile.to_dict() == {}
            assert str(self.failedRotateJsonLogFile) == "class not conform"

            setattr(self.failedRotateJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedRotateJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedRotateJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedRotateJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedRotateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRotateJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedRotateJsonLogFile.to_dict()
        checksum = self.failedRotateJsonLogFile.checksum

        assert self.failedRotateJsonLogFile.update("not_a_dict") == False
        assert self.failedRotateJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedRotateJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedRotateJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedRotateJsonLogFile.checksum == checksum

        with mock.patch.object(FailedRotateLogFile, "to_dict", return_value=False):
            assert self.failedRotateJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedRotateLogFile, "from_dict", return_value=False):
            assert self.failedRotateJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedRotateLogFile, "check_attributes_conformity", return_value=False):
            assert self.failedRotateJsonLogFile.check_attributes_conformity() == False

        self.failedRotateJsonLogFile.lock()
        assert self.failedRotateJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedRotateJsonLogFile.from_dict(data) == False