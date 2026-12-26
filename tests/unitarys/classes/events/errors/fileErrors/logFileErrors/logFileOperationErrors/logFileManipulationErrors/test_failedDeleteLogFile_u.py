"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedDeleteLogFile import *

class Test_failedDeleteLogFile_u(unittest.TestCase):
    """
        testing class of the FailedDeleteLogFile

            attribute:
                failedDeleteLogFile: class to test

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
        self.failedDeleteLogFile = FailedDeleteLogFile(
            id=1,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileManipulationError",
            event="failed delete log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeleteLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeleteLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeleteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeleteLogFile, FailedDeleteLogFile)
        assert isinstance(self.failedDeleteLogFile, FileManipulationError)
        assert isinstance(self.failedDeleteLogFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteLogFile, FileOperationError)
        assert isinstance(self.failedDeleteLogFile, FileOperationEvent)
        assert isinstance(self.failedDeleteLogFile, LogFileError)
        assert isinstance(self.failedDeleteLogFile, LogFileEvent)
        assert isinstance(self.failedDeleteLogFile, ClassError)
        assert isinstance(self.failedDeleteLogFile, ClassEvent)
        assert isinstance(self.failedDeleteLogFile, Error)
        assert isinstance(self.failedDeleteLogFile, Event)
        assert isinstance(self.failedDeleteLogFile, MainClass)
        assert isinstance(self.failedDeleteLogFile, Exception)

        assert self.failedDeleteLogFile.id == 1
        assert self.failedDeleteLogFile.targetFilePath == "data/report.log"
        assert self.failedDeleteLogFile.fileAction == "delete"
        assert self.failedDeleteLogFile.destinationPath == ""
        assert self.failedDeleteLogFile.targetId == 42
        assert self.failedDeleteLogFile.eventType == "logFileManipulationError"
        assert self.failedDeleteLogFile.event == "failed delete log file"
        assert self.failedDeleteLogFile.eventCode == 500
        assert self.failedDeleteLogFile.classType == "FailedDeleteLogFile"
        assert self.failedDeleteLogFile.className == "FailedDeleteLogFile"
        assert self.failedDeleteLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeleteLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "delete"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileManipulationError"
        assert defaultErr.event == "failed delete log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeleteLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeleteLogFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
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
            FailedDeleteLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedDeleteLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedDeleteLogFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedDeleteLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeleteLogFile.to_dict()
        createdError = FailedDeleteLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeleteLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.fileAction == "delete"
        assert createdError.destinationPath == ""
        assert createdError.eventType == "logFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeleteLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeleteLogFile.to_json()
        createdError = FailedDeleteLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeleteLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "logFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeleteLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeleteLogFile.to_bytes()
        createdError = FailedDeleteLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeleteLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "logFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeleteLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedDeleteLogFile.set_target_from_file, self.failedDeleteLogFile.set_target_from_instance):
            self.failedDeleteLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteLogFile.targetId == 55
            assert self.failedDeleteLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteLogFile.targetClassName == "CustomFile"
            assert self.failedDeleteLogFile.targetClassId == 12
            assert self.failedDeleteLogFile.targetClassCode == 0x120
            assert self.failedDeleteLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeleteLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteLogFile.targetFileName == sourceFile.fileName
            assert self.failedDeleteLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedDeleteLogFile.lock()
        assert self.failedDeleteLogFile.set_target_from_file(sourceFile) == False
        assert self.failedDeleteLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeleteLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeleteLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeleteLogFile.update({
            "targetFileSize": 88,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDeleteLogFile.targetFileSize == 88
        assert self.failedDeleteLogFile.targetFilePath == "data/updated.log"
        assert self.failedDeleteLogFile.targetFileName == "updated.log"
        assert self.failedDeleteLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeleteLogFile.targetId == 43
        assert self.failedDeleteLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeleteLogFile(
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
            event="failed delete file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeleteFile_identity",
            description="instance of failed delete log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeleteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed delete log file error_identity",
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
                FailedDeleteLogFile.__init_from_dict__(instance.to_dict()),
                FailedDeleteLogFile.__init_from_json__(instance.to_json()),
                FailedDeleteLogFile.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDeleteLogFile, FileEvent)
        assert isinstance(self.failedDeleteLogFile, FileError)
        assert isinstance(self.failedDeleteLogFile, FileOperationEvent)
        assert isinstance(self.failedDeleteLogFile, FileOperationError)
        assert isinstance(self.failedDeleteLogFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteLogFile, FileManipulationError)
        assert isinstance(self.failedDeleteLogFile, FailedDeleteFile)
        assert isinstance(self.failedDeleteLogFile, LogFileEvent)
        assert isinstance(self.failedDeleteLogFile, LogFileError)
        assert isinstance(self.failedDeleteLogFile, LogFileOperationError)
        assert isinstance(self.failedDeleteLogFile, LogFileManipulationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeleteLogFile.set_target_from_file, self.failedDeleteLogFile.set_target_from_instance):
            self.failedDeleteLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteLogFile.targetLogIsValid == True
            assert self.failedDeleteLogFile.targetLogEntryCount == 2
            assert self.failedDeleteLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedDeleteLogFile.targetLogIsValid == False
            assert self.failedDeleteLogFile.targetLogEntryCount == 2
            assert self.failedDeleteLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedDeleteLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeleteLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedDeleteLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedDeleteLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeleteLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedDeleteLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedDeleteLogFile, attrName, newValue)
            assert getattr(self.failedDeleteLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeleteLogFile, attrName, badValue)

            assert getattr(self.failedDeleteLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeleteLogFile, attrName)
            assert getattr(self.failedDeleteLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeleteLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeleteLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeleteLogFile.check_attributes_conformity() == False
            assert self.failedDeleteLogFile.to_dict() == {}
            assert str(self.failedDeleteLogFile) == "class not conform"

            setattr(self.failedDeleteLogFile, f"_{attrName}", goodValue)
            assert self.failedDeleteLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedDeleteLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedDeleteLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedDeleteLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeleteLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedDeleteLogFile.to_dict()
        checksum = self.failedDeleteLogFile.checksum

        assert self.failedDeleteLogFile.update("not_a_dict") == False
        assert self.failedDeleteLogFile.update({"unknownKey": 1}) == False
        assert self.failedDeleteLogFile.from_dict("not_a_dict") == False
        assert self.failedDeleteLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedDeleteLogFile.checksum == checksum

        with mock.patch.object(FailedDeleteFile, "to_dict", return_value=False):
            assert self.failedDeleteLogFile.to_dict() == {}
        with mock.patch.object(FailedDeleteFile, "from_dict", return_value=False):
            assert self.failedDeleteLogFile.from_dict(data) == False
        with mock.patch.object(FailedDeleteFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeleteLogFile.check_attributes_conformity() == False

        self.failedDeleteLogFile.lock()
        assert self.failedDeleteLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedDeleteLogFile.from_dict(data) == False