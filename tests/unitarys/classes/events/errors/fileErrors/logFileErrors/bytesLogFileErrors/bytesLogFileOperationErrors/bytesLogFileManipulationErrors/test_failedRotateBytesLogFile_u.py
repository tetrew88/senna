"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRotateBytesLogFile import *

class Test_failedRotateBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedRotateBytesLogFile

            attribute:
                failedRotateBytesLogFile: class to test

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
        self.failedRotateBytesLogFile = FailedRotateBytesLogFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileManipulationError",
            event="failed rotate bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRotateBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRotateBytesLogFile",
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
        assert isinstance(self.failedRotateBytesLogFile, FailedRotateBytesLogFile)
        assert isinstance(self.failedRotateBytesLogFile, FileManipulationError)
        assert isinstance(self.failedRotateBytesLogFile, FileManipulationEvent)
        assert isinstance(self.failedRotateBytesLogFile, FileOperationError)
        assert isinstance(self.failedRotateBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedRotateBytesLogFile, ClassError)
        assert isinstance(self.failedRotateBytesLogFile, ClassEvent)
        assert isinstance(self.failedRotateBytesLogFile, Error)
        assert isinstance(self.failedRotateBytesLogFile, Event)
        assert isinstance(self.failedRotateBytesLogFile, MainClass)
        assert isinstance(self.failedRotateBytesLogFile, Exception)

        assert self.failedRotateBytesLogFile.id == 1
        assert self.failedRotateBytesLogFile.targetFilePath == "data/report.log"
        assert self.failedRotateBytesLogFile.fileAction == "rotate"
        assert self.failedRotateBytesLogFile.destinationPath == "data/archive/report.log"
        assert self.failedRotateBytesLogFile.targetId == 42
        assert self.failedRotateBytesLogFile.eventType == "bytesLogFileManipulationError"
        assert self.failedRotateBytesLogFile.event == "failed rotate bytes log file"
        assert self.failedRotateBytesLogFile.eventCode == 500
        assert self.failedRotateBytesLogFile.classType == "FailedRotateBytesLogFile"
        assert self.failedRotateBytesLogFile.className == "FailedRotateBytesLogFile"
        assert self.failedRotateBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRotateBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rotate"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileManipulationError"
        assert defaultErr.event == "failed rotate bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRotateBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRotateBytesLogFile):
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
            FailedRotateBytesLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRotateBytesLogFile.to_dict()
        createdError = FailedRotateBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRotateBytesLogFile)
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
        assert createdError.fileAction == "rotate"
        assert createdError.destinationPath == "data/archive/report.log"
        assert createdError.eventType == "bytesLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRotateBytesLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRotateBytesLogFile.to_json()
        createdError = FailedRotateBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRotateBytesLogFile)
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
            FailedRotateBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRotateBytesLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRotateBytesLogFile.to_bytes()
        createdError = FailedRotateBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRotateBytesLogFile)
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
            FailedRotateBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRotateBytesLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRotateBytesLogFile.set_target_from_file, self.failedRotateBytesLogFile.set_target_from_instance):
            self.failedRotateBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRotateBytesLogFile.targetId == 55
            assert self.failedRotateBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateBytesLogFile.targetClassName == "CustomFile"
            assert self.failedRotateBytesLogFile.targetClassId == 12
            assert self.failedRotateBytesLogFile.targetClassCode == 0x120
            assert self.failedRotateBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedRotateBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedRotateBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRotateBytesLogFile.lock()
        assert self.failedRotateBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedRotateBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRotateBytesLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRotateBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRotateBytesLogFile.update({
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
        assert self.failedRotateBytesLogFile.targetFileSize == 88
        assert self.failedRotateBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedRotateBytesLogFile.targetFileName == "updated.log"
        assert self.failedRotateBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRotateBytesLogFile.targetId == 43
        assert self.failedRotateBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRotateBytesLogFile(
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
            event="failed rotate log file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRotateLogFile_identity",
            description="instance of failed rotate bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRotateLogFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rotate bytes log file error_identity",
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
                FailedRotateBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedRotateBytesLogFile.__init_from_json__(instance.to_json()),
                FailedRotateBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRotateBytesLogFile, FileEvent)
        assert isinstance(self.failedRotateBytesLogFile, FileError)
        assert isinstance(self.failedRotateBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedRotateBytesLogFile, FileOperationError)
        assert isinstance(self.failedRotateBytesLogFile, FileManipulationEvent)
        assert isinstance(self.failedRotateBytesLogFile, FileManipulationError)
        assert isinstance(self.failedRotateBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedRotateBytesLogFile, BytesFileError)
        assert isinstance(self.failedRotateBytesLogFile, BytesFileOperationError)
        assert isinstance(self.failedRotateBytesLogFile, BytesFileManipulationError)
        assert isinstance(self.failedRotateBytesLogFile, LogFileEvent)
        assert isinstance(self.failedRotateBytesLogFile, LogFileError)
        assert isinstance(self.failedRotateBytesLogFile, LogFileOperationError)
        assert isinstance(self.failedRotateBytesLogFile, LogFileManipulationError)
        assert isinstance(self.failedRotateBytesLogFile, FailedRotateLogFile)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileOperationError)
        assert isinstance(self.failedRotateBytesLogFile, BytesLogFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedRotateBytesLogFile.set_target_from_file, self.failedRotateBytesLogFile.set_target_from_instance):
            self.failedRotateBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedRotateBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedRotateBytesLogFile.targetBytesFormat == "png"
            assert self.failedRotateBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedRotateBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRotateBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedRotateBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedRotateBytesLogFile, attrName, newValue)
            assert getattr(self.failedRotateBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRotateBytesLogFile, attrName, badValue)

            assert getattr(self.failedRotateBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRotateBytesLogFile, attrName)
            assert getattr(self.failedRotateBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRotateBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRotateBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRotateBytesLogFile.check_attributes_conformity() == False
            assert self.failedRotateBytesLogFile.to_dict() == {}
            assert str(self.failedRotateBytesLogFile) == "class not conform"

            setattr(self.failedRotateBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedRotateBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedRotateBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedRotateBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedRotateBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRotateBytesLogFile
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

        for setTarget in (self.failedRotateBytesLogFile.set_target_from_file, self.failedRotateBytesLogFile.set_target_from_instance):
            self.failedRotateBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRotateBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRotateBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRotateBytesLogFile.targetLogIsValid == True
            assert self.failedRotateBytesLogFile.targetLogEntryCount == 2
            assert self.failedRotateBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedRotateBytesLogFile.targetLogIsValid == False
            assert self.failedRotateBytesLogFile.targetLogEntryCount == 2
            assert self.failedRotateBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedRotateBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRotateBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedRotateBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedRotateBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedRotateBytesLogFile, attrName, newValue)
            assert getattr(self.failedRotateBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRotateBytesLogFile, attrName, badValue)

            assert getattr(self.failedRotateBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedRotateBytesLogFile, attrName)
            assert getattr(self.failedRotateBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRotateBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRotateBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRotateBytesLogFile.check_attributes_conformity() == False
            assert self.failedRotateBytesLogFile.to_dict() == {}
            assert str(self.failedRotateBytesLogFile) == "class not conform"

            setattr(self.failedRotateBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedRotateBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedRotateBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedRotateBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedRotateBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRotateBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedRotateBytesLogFile.to_dict()
        checksum = self.failedRotateBytesLogFile.checksum

        assert self.failedRotateBytesLogFile.update("not_a_dict") == False
        assert self.failedRotateBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedRotateBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedRotateBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedRotateBytesLogFile.checksum == checksum

        with mock.patch.object(FailedRotateLogFile, "to_dict", return_value=False):
            assert self.failedRotateBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedRotateLogFile, "from_dict", return_value=False):
            assert self.failedRotateBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedRotateLogFile, "check_attributes_conformity", return_value=False):
            assert self.failedRotateBytesLogFile.check_attributes_conformity() == False

        self.failedRotateBytesLogFile.lock()
        assert self.failedRotateBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedRotateBytesLogFile.from_dict(data) == False