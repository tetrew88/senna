"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedMoveBytesLogFile import *

class Test_failedMoveBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedMoveBytesLogFile

            attribute:
                failedMoveBytesLogFile: class to test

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
        self.failedMoveBytesLogFile = FailedMoveBytesLogFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="move",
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
            eventType="bytesLogFileManipulationError",
            event="failed move bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedMoveBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedMoveBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedMoveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedMoveBytesLogFile, FailedMoveBytesLogFile)
        assert isinstance(self.failedMoveBytesLogFile, FileManipulationError)
        assert isinstance(self.failedMoveBytesLogFile, FileManipulationEvent)
        assert isinstance(self.failedMoveBytesLogFile, FileOperationError)
        assert isinstance(self.failedMoveBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedMoveBytesLogFile, ClassError)
        assert isinstance(self.failedMoveBytesLogFile, ClassEvent)
        assert isinstance(self.failedMoveBytesLogFile, Error)
        assert isinstance(self.failedMoveBytesLogFile, Event)
        assert isinstance(self.failedMoveBytesLogFile, MainClass)
        assert isinstance(self.failedMoveBytesLogFile, Exception)

        assert self.failedMoveBytesLogFile.id == 1
        assert self.failedMoveBytesLogFile.targetFilePath == "data/report.log"
        assert self.failedMoveBytesLogFile.fileAction == "move"
        assert self.failedMoveBytesLogFile.destinationPath == "data/archive/report.log"
        assert self.failedMoveBytesLogFile.targetId == 42
        assert self.failedMoveBytesLogFile.eventType == "bytesLogFileManipulationError"
        assert self.failedMoveBytesLogFile.event == "failed move bytes log file"
        assert self.failedMoveBytesLogFile.eventCode == 500
        assert self.failedMoveBytesLogFile.classType == "FailedMoveBytesLogFile"
        assert self.failedMoveBytesLogFile.className == "FailedMoveBytesLogFile"
        assert self.failedMoveBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedMoveBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "move"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileManipulationError"
        assert defaultErr.event == "failed move bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedMoveBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedMoveBytesLogFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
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
            FailedMoveBytesLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedMoveBytesLogFile.to_dict()
        createdError = FailedMoveBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedMoveBytesLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.fileAction == "move"
        assert createdError.destinationPath == "data/archive/report.log"
        assert createdError.eventType == "bytesLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedMoveBytesLogFile.to_json()
        createdError = FailedMoveBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedMoveBytesLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedMoveBytesLogFile.to_bytes()
        createdError = FailedMoveBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedMoveBytesLogFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedMoveBytesLogFile.set_target_from_file, self.failedMoveBytesLogFile.set_target_from_instance):
            self.failedMoveBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedMoveBytesLogFile.targetId == 55
            assert self.failedMoveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveBytesLogFile.targetClassName == "CustomFile"
            assert self.failedMoveBytesLogFile.targetClassId == 12
            assert self.failedMoveBytesLogFile.targetClassCode == 0x120
            assert self.failedMoveBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedMoveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedMoveBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedMoveBytesLogFile.lock()
        assert self.failedMoveBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedMoveBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedMoveBytesLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedMoveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedMoveBytesLogFile.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedMoveBytesLogFile.targetFileSize == 88
        assert self.failedMoveBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedMoveBytesLogFile.targetFileName == "updated.log"
        assert self.failedMoveBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedMoveBytesLogFile.targetId == 43
        assert self.failedMoveBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedMoveBytesLogFile(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed move file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedMoveFile_identity",
            description="instance of failed move bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedMoveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed move bytes log file error_identity",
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
                FailedMoveBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedMoveBytesLogFile.__init_from_json__(instance.to_json()),
                FailedMoveBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedMoveBytesLogFile, FileEvent)
        assert isinstance(self.failedMoveBytesLogFile, FileError)
        assert isinstance(self.failedMoveBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedMoveBytesLogFile, FileOperationError)
        assert isinstance(self.failedMoveBytesLogFile, FileManipulationEvent)
        assert isinstance(self.failedMoveBytesLogFile, FileManipulationError)
        assert isinstance(self.failedMoveBytesLogFile, FailedMoveFile)
        assert isinstance(self.failedMoveBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedMoveBytesLogFile, BytesFileError)
        assert isinstance(self.failedMoveBytesLogFile, BytesFileOperationError)
        assert isinstance(self.failedMoveBytesLogFile, BytesFileManipulationError)
        assert isinstance(self.failedMoveBytesLogFile, FailedMoveBytesFile)
        assert isinstance(self.failedMoveBytesLogFile, LogFileEvent)
        assert isinstance(self.failedMoveBytesLogFile, LogFileError)
        assert isinstance(self.failedMoveBytesLogFile, LogFileOperationError)
        assert isinstance(self.failedMoveBytesLogFile, LogFileManipulationError)
        assert isinstance(self.failedMoveBytesLogFile, FailedMoveLogFile)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileOperationError)
        assert isinstance(self.failedMoveBytesLogFile, BytesLogFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedMoveBytesLogFile.set_target_from_file, self.failedMoveBytesLogFile.set_target_from_instance):
            self.failedMoveBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedMoveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedMoveBytesLogFile.targetBytesFormat == "png"
            assert self.failedMoveBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedMoveBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedMoveBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedMoveBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedMoveBytesLogFile, attrName, newValue)
            assert getattr(self.failedMoveBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedMoveBytesLogFile, attrName, badValue)

            assert getattr(self.failedMoveBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedMoveBytesLogFile, attrName)
            assert getattr(self.failedMoveBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedMoveBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedMoveBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedMoveBytesLogFile.check_attributes_conformity() == False
            assert self.failedMoveBytesLogFile.to_dict() == {}
            assert str(self.failedMoveBytesLogFile) == "class not conform"

            setattr(self.failedMoveBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedMoveBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedMoveBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedMoveBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedMoveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedMoveBytesLogFile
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

        for setTarget in (self.failedMoveBytesLogFile.set_target_from_file, self.failedMoveBytesLogFile.set_target_from_instance):
            self.failedMoveBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedMoveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveBytesLogFile.targetLogIsValid == True
            assert self.failedMoveBytesLogFile.targetLogEntryCount == 2
            assert self.failedMoveBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedMoveBytesLogFile.targetLogIsValid == False
            assert self.failedMoveBytesLogFile.targetLogEntryCount == 2
            assert self.failedMoveBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedMoveBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedMoveBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedMoveBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedMoveBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedMoveBytesLogFile, attrName, newValue)
            assert getattr(self.failedMoveBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedMoveBytesLogFile, attrName, badValue)

            assert getattr(self.failedMoveBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedMoveBytesLogFile, attrName)
            assert getattr(self.failedMoveBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedMoveBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedMoveBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedMoveBytesLogFile.check_attributes_conformity() == False
            assert self.failedMoveBytesLogFile.to_dict() == {}
            assert str(self.failedMoveBytesLogFile) == "class not conform"

            setattr(self.failedMoveBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedMoveBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedMoveBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedMoveBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedMoveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedMoveBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedMoveBytesLogFile.to_dict()
        checksum = self.failedMoveBytesLogFile.checksum

        assert self.failedMoveBytesLogFile.update("not_a_dict") == False
        assert self.failedMoveBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedMoveBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedMoveBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedMoveBytesLogFile.checksum == checksum

        with mock.patch.object(FailedMoveBytesFile, "to_dict", return_value=False):
            assert self.failedMoveBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedMoveBytesFile, "from_dict", return_value=False):
            assert self.failedMoveBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedMoveBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedMoveBytesLogFile.check_attributes_conformity() == False

        self.failedMoveBytesLogFile.lock()
        assert self.failedMoveBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedMoveBytesLogFile.from_dict(data) == False