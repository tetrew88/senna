"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.failedWriteBytesLogFile import *

class Test_failedWriteBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedWriteBytesLogFile

            attribute:
                failedWriteBytesLogFile: class to test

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
        self.failedWriteBytesLogFile = FailedWriteBytesLogFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileWriteError",
            event="failed write bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedWriteBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedWriteBytesLogFile",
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
        assert isinstance(self.failedWriteBytesLogFile, FailedWriteBytesLogFile)
        assert isinstance(self.failedWriteBytesLogFile, FileWriteError)
        assert isinstance(self.failedWriteBytesLogFile, FileWriteEvent)
        assert isinstance(self.failedWriteBytesLogFile, FileOperationError)
        assert isinstance(self.failedWriteBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedWriteBytesLogFile, ClassError)
        assert isinstance(self.failedWriteBytesLogFile, ClassEvent)
        assert isinstance(self.failedWriteBytesLogFile, Error)
        assert isinstance(self.failedWriteBytesLogFile, Event)
        assert isinstance(self.failedWriteBytesLogFile, MainClass)
        assert isinstance(self.failedWriteBytesLogFile, Exception)

        assert self.failedWriteBytesLogFile.id == 1
        assert self.failedWriteBytesLogFile.targetFilePath == "data/report.log"
        assert self.failedWriteBytesLogFile.fileAction == "write"
        assert self.failedWriteBytesLogFile.targetId == 42
        assert self.failedWriteBytesLogFile.eventType == "bytesLogFileWriteError"
        assert self.failedWriteBytesLogFile.event == "failed write bytes log file"
        assert self.failedWriteBytesLogFile.eventCode == 500
        assert self.failedWriteBytesLogFile.classType == "FailedWriteBytesLogFile"
        assert self.failedWriteBytesLogFile.className == "FailedWriteBytesLogFile"
        assert self.failedWriteBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedWriteBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileWriteError"
        assert defaultErr.event == "failed write bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedWriteBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedWriteBytesLogFile):
            raise defaultErr
        with self.assertRaises(FileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            FailedWriteBytesLogFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedWriteBytesLogFile.to_dict()
        createdError = FailedWriteBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedWriteBytesLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "bytesLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedWriteBytesLogFile.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedWriteBytesLogFile.to_json()
        createdError = FailedWriteBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedWriteBytesLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedWriteBytesLogFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedWriteBytesLogFile.to_bytes()
        createdError = FailedWriteBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedWriteBytesLogFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedWriteBytesLogFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedWriteBytesLogFile.set_target_from_file, self.failedWriteBytesLogFile.set_target_from_instance):
            self.failedWriteBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedWriteBytesLogFile.targetId == 55
            assert self.failedWriteBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteBytesLogFile.targetClassName == "CustomFile"
            assert self.failedWriteBytesLogFile.targetClassId == 12
            assert self.failedWriteBytesLogFile.targetClassCode == 0x120
            assert self.failedWriteBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedWriteBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedWriteBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedWriteBytesLogFile.lock()
        assert self.failedWriteBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedWriteBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedWriteBytesLogFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedWriteBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedWriteBytesLogFile.update({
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
        assert self.failedWriteBytesLogFile.targetFileSize == 88
        assert self.failedWriteBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedWriteBytesLogFile.targetFileName == "updated.log"
        assert self.failedWriteBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedWriteBytesLogFile.targetId == 43
        assert self.failedWriteBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedWriteBytesLogFile(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            description="instance of failed write bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed write bytes log file error_identity",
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
                FailedWriteBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedWriteBytesLogFile.__init_from_json__(instance.to_json()),
                FailedWriteBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedWriteBytesLogFile, FileEvent)
        assert isinstance(self.failedWriteBytesLogFile, FileError)
        assert isinstance(self.failedWriteBytesLogFile, FileOperationEvent)
        assert isinstance(self.failedWriteBytesLogFile, FileOperationError)
        assert isinstance(self.failedWriteBytesLogFile, FileWriteEvent)
        assert isinstance(self.failedWriteBytesLogFile, FileWriteError)
        assert isinstance(self.failedWriteBytesLogFile, FailedWriteFile)
        assert isinstance(self.failedWriteBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedWriteBytesLogFile, BytesFileError)
        assert isinstance(self.failedWriteBytesLogFile, BytesFileOperationError)
        assert isinstance(self.failedWriteBytesLogFile, BytesFileWriteError)
        assert isinstance(self.failedWriteBytesLogFile, FailedWriteBytesFile)
        assert isinstance(self.failedWriteBytesLogFile, LogFileEvent)
        assert isinstance(self.failedWriteBytesLogFile, LogFileError)
        assert isinstance(self.failedWriteBytesLogFile, LogFileOperationError)
        assert isinstance(self.failedWriteBytesLogFile, LogFileWriteError)
        assert isinstance(self.failedWriteBytesLogFile, FailedWriteLogFile)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileOperationError)
        assert isinstance(self.failedWriteBytesLogFile, BytesLogFileWriteError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedWriteBytesLogFile.set_target_from_file, self.failedWriteBytesLogFile.set_target_from_instance):
            self.failedWriteBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedWriteBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedWriteBytesLogFile.targetBytesFormat == "png"
            assert self.failedWriteBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedWriteBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedWriteBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedWriteBytesLogFile, attrName, newValue)
            assert getattr(self.failedWriteBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteBytesLogFile, attrName, badValue)

            assert getattr(self.failedWriteBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedWriteBytesLogFile, attrName)
            assert getattr(self.failedWriteBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteBytesLogFile.check_attributes_conformity() == False
            assert self.failedWriteBytesLogFile.to_dict() == {}
            assert str(self.failedWriteBytesLogFile) == "class not conform"

            setattr(self.failedWriteBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedWriteBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedWriteBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedWriteBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedWriteBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteBytesLogFile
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

        for setTarget in (self.failedWriteBytesLogFile.set_target_from_file, self.failedWriteBytesLogFile.set_target_from_instance):
            self.failedWriteBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedWriteBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteBytesLogFile.targetLogIsValid == True
            assert self.failedWriteBytesLogFile.targetLogEntryCount == 2
            assert self.failedWriteBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedWriteBytesLogFile.targetLogIsValid == False
            assert self.failedWriteBytesLogFile.targetLogEntryCount == 2
            assert self.failedWriteBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedWriteBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedWriteBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedWriteBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedWriteBytesLogFile, attrName, newValue)
            assert getattr(self.failedWriteBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteBytesLogFile, attrName, badValue)

            assert getattr(self.failedWriteBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedWriteBytesLogFile, attrName)
            assert getattr(self.failedWriteBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteBytesLogFile.check_attributes_conformity() == False
            assert self.failedWriteBytesLogFile.to_dict() == {}
            assert str(self.failedWriteBytesLogFile) == "class not conform"

            setattr(self.failedWriteBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedWriteBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedWriteBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedWriteBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedWriteBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedWriteBytesLogFile.to_dict()
        checksum = self.failedWriteBytesLogFile.checksum

        assert self.failedWriteBytesLogFile.update("not_a_dict") == False
        assert self.failedWriteBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedWriteBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedWriteBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedWriteBytesLogFile.checksum == checksum

        with mock.patch.object(FailedWriteBytesFile, "to_dict", return_value=False):
            assert self.failedWriteBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedWriteBytesFile, "from_dict", return_value=False):
            assert self.failedWriteBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedWriteBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedWriteBytesLogFile.check_attributes_conformity() == False

        self.failedWriteBytesLogFile.lock()
        assert self.failedWriteBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedWriteBytesLogFile.from_dict(data) == False