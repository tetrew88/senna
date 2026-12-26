"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.invalidBytesLogFileEntry import *

class Test_invalidBytesLogFileEntry_u(unittest.TestCase):
    """
        testing class of the InvalidBytesLogFileEntry

            attribute:
                invalidBytesLogFileEntry: class to test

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
        self.invalidBytesLogFileEntry = InvalidBytesLogFileEntry(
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
            event="invalid bytes log file entry",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidBytesLogFileEntry",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidBytesLogFileEntry",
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
        assert isinstance(self.invalidBytesLogFileEntry, InvalidBytesLogFileEntry)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileWriteError)
        assert isinstance(self.invalidBytesLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidBytesLogFileEntry, FileOperationError)
        assert isinstance(self.invalidBytesLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileEvent)
        assert isinstance(self.invalidBytesLogFileEntry, ClassError)
        assert isinstance(self.invalidBytesLogFileEntry, ClassEvent)
        assert isinstance(self.invalidBytesLogFileEntry, Error)
        assert isinstance(self.invalidBytesLogFileEntry, Event)
        assert isinstance(self.invalidBytesLogFileEntry, MainClass)
        assert isinstance(self.invalidBytesLogFileEntry, Exception)

        assert self.invalidBytesLogFileEntry.id == 1
        assert self.invalidBytesLogFileEntry.targetFilePath == "data/report.log"
        assert self.invalidBytesLogFileEntry.fileAction == "write"
        assert self.invalidBytesLogFileEntry.targetId == 42
        assert self.invalidBytesLogFileEntry.eventType == "bytesLogFileWriteError"
        assert self.invalidBytesLogFileEntry.event == "invalid bytes log file entry"
        assert self.invalidBytesLogFileEntry.eventCode == 422
        assert self.invalidBytesLogFileEntry.classType == "InvalidBytesLogFileEntry"
        assert self.invalidBytesLogFileEntry.className == "InvalidBytesLogFileEntry"
        assert self.invalidBytesLogFileEntry.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidBytesLogFileEntry(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileWriteError"
        assert defaultErr.event == "invalid bytes log file entry"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidBytesLogFileEntry"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidBytesLogFileEntry):
            raise defaultErr
        with self.assertRaises(BytesLogFileWriteError):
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
            InvalidBytesLogFileEntry(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidBytesLogFileEntry.to_dict()
        createdError = InvalidBytesLogFileEntry.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidBytesLogFileEntry)
        assert isinstance(createdError, BytesLogFileWriteError)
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
            InvalidBytesLogFileEntry.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidBytesLogFileEntry.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidBytesLogFileEntry.to_json()
        createdError = InvalidBytesLogFileEntry.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidBytesLogFileEntry)
        assert isinstance(createdError, BytesLogFileWriteError)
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
            InvalidBytesLogFileEntry.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidBytesLogFileEntry.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidBytesLogFileEntry.to_bytes()
        createdError = InvalidBytesLogFileEntry.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidBytesLogFileEntry)
        assert isinstance(createdError, BytesLogFileWriteError)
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
            InvalidBytesLogFileEntry.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidBytesLogFileEntry.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidBytesLogFileEntry.set_target_from_file, self.invalidBytesLogFileEntry.set_target_from_instance):
            self.invalidBytesLogFileEntry.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileEntry.targetId == 55
            assert self.invalidBytesLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileEntry.targetClassName == "CustomFile"
            assert self.invalidBytesLogFileEntry.targetClassId == 12
            assert self.invalidBytesLogFileEntry.targetClassCode == 0x120
            assert self.invalidBytesLogFileEntry.targetFileSize == sourceFile.fileSize
            assert self.invalidBytesLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileEntry.targetFileName == sourceFile.fileName
            assert self.invalidBytesLogFileEntry.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidBytesLogFileEntry.lock()
        assert self.invalidBytesLogFileEntry.set_target_from_file(sourceFile) == False
        assert self.invalidBytesLogFileEntry.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidBytesLogFileEntry.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidBytesLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidBytesLogFileEntry.update({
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
        assert self.invalidBytesLogFileEntry.targetFileSize == 88
        assert self.invalidBytesLogFileEntry.targetFilePath == "data/updated.log"
        assert self.invalidBytesLogFileEntry.targetFileName == "updated.log"
        assert self.invalidBytesLogFileEntry.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidBytesLogFileEntry.targetId == 43
        assert self.invalidBytesLogFileEntry.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesLogFileEntry(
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
            description="instance of invalid bytes log file entry error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid bytes log file entry error_identity",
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
                InvalidBytesLogFileEntry.__init_from_dict__(instance.to_dict()),
                InvalidBytesLogFileEntry.__init_from_json__(instance.to_json()),
                InvalidBytesLogFileEntry.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidBytesLogFileEntry, FileEvent)
        assert isinstance(self.invalidBytesLogFileEntry, FileError)
        assert isinstance(self.invalidBytesLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidBytesLogFileEntry, FileOperationError)
        assert isinstance(self.invalidBytesLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidBytesLogFileEntry, FileWriteError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesFileEvent)
        assert isinstance(self.invalidBytesLogFileEntry, BytesFileError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesFileOperationError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesFileWriteError)
        assert isinstance(self.invalidBytesLogFileEntry, InvalidBytesFileData)
        assert isinstance(self.invalidBytesLogFileEntry, LogFileEvent)
        assert isinstance(self.invalidBytesLogFileEntry, LogFileError)
        assert isinstance(self.invalidBytesLogFileEntry, LogFileOperationError)
        assert isinstance(self.invalidBytesLogFileEntry, LogFileWriteError)
        assert isinstance(self.invalidBytesLogFileEntry, InvalidLogFileEntry)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileEvent)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileOperationError)
        assert isinstance(self.invalidBytesLogFileEntry, BytesLogFileWriteError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.invalidBytesLogFileEntry.set_target_from_file, self.invalidBytesLogFileEntry.set_target_from_instance):
            self.invalidBytesLogFileEntry.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileEntry.targetBytesIsAnalyzed == True
            assert self.invalidBytesLogFileEntry.targetBytesFormat == "png"
            assert self.invalidBytesLogFileEntry.targetBytesIsBinary == True

            checksum = self.invalidBytesLogFileEntry.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesLogFileEntry.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = InvalidBytesLogFileEntry()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesLogFileEntry, attrName, newValue)
            assert getattr(self.invalidBytesLogFileEntry, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesLogFileEntry, attrName, badValue)

            assert getattr(self.invalidBytesLogFileEntry, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesLogFileEntry, attrName)
            assert getattr(self.invalidBytesLogFileEntry, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesLogFileEntry, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesLogFileEntry, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesLogFileEntry.check_attributes_conformity() == False
            assert self.invalidBytesLogFileEntry.to_dict() == {}
            assert str(self.invalidBytesLogFileEntry) == "class not conform"

            setattr(self.invalidBytesLogFileEntry, f"_{attrName}", goodValue)
            assert self.invalidBytesLogFileEntry.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.invalidBytesLogFileEntry.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.invalidBytesLogFileEntry.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = InvalidBytesLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesLogFileEntry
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

        for setTarget in (self.invalidBytesLogFileEntry.set_target_from_file, self.invalidBytesLogFileEntry.set_target_from_instance):
            self.invalidBytesLogFileEntry.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidBytesLogFileEntry.targetLogIsValid == True
            assert self.invalidBytesLogFileEntry.targetLogEntryCount == 2
            assert self.invalidBytesLogFileEntry.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidBytesLogFileEntry.targetLogIsValid == False
            assert self.invalidBytesLogFileEntry.targetLogEntryCount == 2
            assert self.invalidBytesLogFileEntry.targetLogDamagedLineCount == 1

            checksum = self.invalidBytesLogFileEntry.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesLogFileEntry.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidBytesLogFileEntry()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidBytesLogFileEntry(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidBytesLogFileEntry, attrName, newValue)
            assert getattr(self.invalidBytesLogFileEntry, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesLogFileEntry, attrName, badValue)

            assert getattr(self.invalidBytesLogFileEntry, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidBytesLogFileEntry, attrName)
            assert getattr(self.invalidBytesLogFileEntry, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesLogFileEntry, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesLogFileEntry, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesLogFileEntry.check_attributes_conformity() == False
            assert self.invalidBytesLogFileEntry.to_dict() == {}
            assert str(self.invalidBytesLogFileEntry) == "class not conform"

            setattr(self.invalidBytesLogFileEntry, f"_{attrName}", goodValue)
            assert self.invalidBytesLogFileEntry.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidBytesLogFileEntry.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidBytesLogFileEntry.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidBytesLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesLogFileEntry
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.invalidBytesLogFileEntry.to_dict()
        checksum = self.invalidBytesLogFileEntry.checksum

        assert self.invalidBytesLogFileEntry.update("not_a_dict") == False
        assert self.invalidBytesLogFileEntry.update({"unknownKey": 1}) == False
        assert self.invalidBytesLogFileEntry.from_dict("not_a_dict") == False
        assert self.invalidBytesLogFileEntry.from_dict({"targetLogIsValid": False}) == False
        assert self.invalidBytesLogFileEntry.checksum == checksum

        with mock.patch.object(InvalidBytesFileData, "to_dict", return_value=False):
            assert self.invalidBytesLogFileEntry.to_dict() == {}
        with mock.patch.object(InvalidBytesFileData, "from_dict", return_value=False):
            assert self.invalidBytesLogFileEntry.from_dict(data) == False
        with mock.patch.object(InvalidBytesFileData, "check_attributes_conformity", return_value=False):
            assert self.invalidBytesLogFileEntry.check_attributes_conformity() == False

        self.invalidBytesLogFileEntry.lock()
        assert self.invalidBytesLogFileEntry.update({"targetLogIsValid": False}) == False
        assert self.invalidBytesLogFileEntry.from_dict(data) == False