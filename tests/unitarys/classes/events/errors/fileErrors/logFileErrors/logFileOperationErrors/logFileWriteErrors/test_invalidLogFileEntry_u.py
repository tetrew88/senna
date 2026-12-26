"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.invalidLogFileEntry import *

class Test_invalidLogFileEntry_u(unittest.TestCase):
    """
        testing class of the InvalidLogFileEntry

            attribute:
                invalidLogFileEntry: class to test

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
        self.invalidLogFileEntry = InvalidLogFileEntry(
            id=1,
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
            eventType="logFileWriteError",
            event="invalid log file entry",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidLogFileEntry",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidLogFileEntry",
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
        assert isinstance(self.invalidLogFileEntry, InvalidLogFileEntry)
        assert isinstance(self.invalidLogFileEntry, LogFileWriteError)
        assert isinstance(self.invalidLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidLogFileEntry, FileOperationError)
        assert isinstance(self.invalidLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidLogFileEntry, LogFileError)
        assert isinstance(self.invalidLogFileEntry, LogFileEvent)
        assert isinstance(self.invalidLogFileEntry, ClassError)
        assert isinstance(self.invalidLogFileEntry, ClassEvent)
        assert isinstance(self.invalidLogFileEntry, Error)
        assert isinstance(self.invalidLogFileEntry, Event)
        assert isinstance(self.invalidLogFileEntry, MainClass)
        assert isinstance(self.invalidLogFileEntry, Exception)

        assert self.invalidLogFileEntry.id == 1
        assert self.invalidLogFileEntry.targetFilePath == "data/report.log"
        assert self.invalidLogFileEntry.fileAction == "write"
        assert self.invalidLogFileEntry.targetId == 42
        assert self.invalidLogFileEntry.eventType == "logFileWriteError"
        assert self.invalidLogFileEntry.event == "invalid log file entry"
        assert self.invalidLogFileEntry.eventCode == 422
        assert self.invalidLogFileEntry.classType == "InvalidLogFileEntry"
        assert self.invalidLogFileEntry.className == "InvalidLogFileEntry"
        assert self.invalidLogFileEntry.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidLogFileEntry(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileWriteError"
        assert defaultErr.event == "invalid log file entry"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidLogFileEntry"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidLogFileEntry):
            raise defaultErr
        with self.assertRaises(LogFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            InvalidLogFileEntry(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidLogFileEntry(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidLogFileEntry(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidLogFileEntry.to_dict()
        createdError = InvalidLogFileEntry.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidLogFileEntry)
        assert isinstance(createdError, LogFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "logFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidLogFileEntry.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidLogFileEntry.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidLogFileEntry.to_json()
        createdError = InvalidLogFileEntry.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidLogFileEntry)
        assert isinstance(createdError, LogFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "logFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidLogFileEntry.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidLogFileEntry.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidLogFileEntry.to_bytes()
        createdError = InvalidLogFileEntry.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidLogFileEntry)
        assert isinstance(createdError, LogFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "logFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidLogFileEntry.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidLogFileEntry.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidLogFileEntry.set_target_from_file, self.invalidLogFileEntry.set_target_from_instance):
            self.invalidLogFileEntry.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidLogFileEntry.targetId == 55
            assert self.invalidLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidLogFileEntry.targetClassName == "CustomFile"
            assert self.invalidLogFileEntry.targetClassId == 12
            assert self.invalidLogFileEntry.targetClassCode == 0x120
            assert self.invalidLogFileEntry.targetFileSize == sourceFile.fileSize
            assert self.invalidLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidLogFileEntry.targetFileName == sourceFile.fileName
            assert self.invalidLogFileEntry.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidLogFileEntry.lock()
        assert self.invalidLogFileEntry.set_target_from_file(sourceFile) == False
        assert self.invalidLogFileEntry.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidLogFileEntry.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidLogFileEntry.update({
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
        assert self.invalidLogFileEntry.targetFileSize == 88
        assert self.invalidLogFileEntry.targetFilePath == "data/updated.log"
        assert self.invalidLogFileEntry.targetFileName == "updated.log"
        assert self.invalidLogFileEntry.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidLogFileEntry.targetId == 43
        assert self.invalidLogFileEntry.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidLogFileEntry(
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
            description="instance of invalid log file entry error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid log file entry error_identity",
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
                InvalidLogFileEntry.__init_from_dict__(instance.to_dict()),
                InvalidLogFileEntry.__init_from_json__(instance.to_json()),
                InvalidLogFileEntry.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidLogFileEntry, FileEvent)
        assert isinstance(self.invalidLogFileEntry, FileError)
        assert isinstance(self.invalidLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidLogFileEntry, FileOperationError)
        assert isinstance(self.invalidLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidLogFileEntry, FileWriteError)
        assert isinstance(self.invalidLogFileEntry, LogFileEvent)
        assert isinstance(self.invalidLogFileEntry, LogFileError)
        assert isinstance(self.invalidLogFileEntry, LogFileOperationError)
        assert isinstance(self.invalidLogFileEntry, LogFileWriteError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidLogFileEntry.set_target_from_file, self.invalidLogFileEntry.set_target_from_instance):
            self.invalidLogFileEntry.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidLogFileEntry.targetLogIsValid == True
            assert self.invalidLogFileEntry.targetLogEntryCount == 2
            assert self.invalidLogFileEntry.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidLogFileEntry.targetLogIsValid == False
            assert self.invalidLogFileEntry.targetLogEntryCount == 2
            assert self.invalidLogFileEntry.targetLogDamagedLineCount == 1

            checksum = self.invalidLogFileEntry.checksum
            assert setTarget(basicFile) == False
            assert self.invalidLogFileEntry.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidLogFileEntry()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidLogFileEntry(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidLogFileEntry(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidLogFileEntry(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidLogFileEntry, attrName, newValue)
            assert getattr(self.invalidLogFileEntry, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidLogFileEntry, attrName, badValue)

            assert getattr(self.invalidLogFileEntry, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidLogFileEntry, attrName)
            assert getattr(self.invalidLogFileEntry, f"check_{attrName}_conformity")() == True

            setattr(self.invalidLogFileEntry, f"_{attrName}", badValue)
            assert getattr(self.invalidLogFileEntry, f"check_{attrName}_conformity")() == False
            assert self.invalidLogFileEntry.check_attributes_conformity() == False
            assert self.invalidLogFileEntry.to_dict() == {}
            assert str(self.invalidLogFileEntry) == "class not conform"

            setattr(self.invalidLogFileEntry, f"_{attrName}", goodValue)
            assert self.invalidLogFileEntry.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidLogFileEntry.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidLogFileEntry.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidLogFileEntry
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)