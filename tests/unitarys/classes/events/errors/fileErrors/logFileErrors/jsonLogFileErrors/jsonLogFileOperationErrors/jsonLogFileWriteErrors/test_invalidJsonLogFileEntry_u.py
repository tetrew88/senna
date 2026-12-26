"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.invalidJsonLogFileEntry import *

class Test_invalidJsonLogFileEntry_u(unittest.TestCase):
    """
        testing class of the InvalidJsonLogFileEntry

            attribute:
                invalidJsonLogFileEntry: class to test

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
        self.invalidJsonLogFileEntry = InvalidJsonLogFileEntry(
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
            event="invalid json log file entry",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonLogFileEntry",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonLogFileEntry",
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
        assert isinstance(self.invalidJsonLogFileEntry, InvalidJsonLogFileEntry)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileWriteError)
        assert isinstance(self.invalidJsonLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidJsonLogFileEntry, FileOperationError)
        assert isinstance(self.invalidJsonLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFileEntry, ClassError)
        assert isinstance(self.invalidJsonLogFileEntry, ClassEvent)
        assert isinstance(self.invalidJsonLogFileEntry, Error)
        assert isinstance(self.invalidJsonLogFileEntry, Event)
        assert isinstance(self.invalidJsonLogFileEntry, MainClass)
        assert isinstance(self.invalidJsonLogFileEntry, Exception)

        assert self.invalidJsonLogFileEntry.id == 1
        assert self.invalidJsonLogFileEntry.targetFilePath == "data/report.log"
        assert self.invalidJsonLogFileEntry.fileAction == "write"
        assert self.invalidJsonLogFileEntry.targetId == 42
        assert self.invalidJsonLogFileEntry.eventType == "jsonLogFileWriteError"
        assert self.invalidJsonLogFileEntry.event == "invalid json log file entry"
        assert self.invalidJsonLogFileEntry.eventCode == 422
        assert self.invalidJsonLogFileEntry.classType == "InvalidJsonLogFileEntry"
        assert self.invalidJsonLogFileEntry.className == "InvalidJsonLogFileEntry"
        assert self.invalidJsonLogFileEntry.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonLogFileEntry(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileWriteError"
        assert defaultErr.event == "invalid json log file entry"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonLogFileEntry"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonLogFileEntry):
            raise defaultErr
        with self.assertRaises(JsonLogFileWriteError):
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
            InvalidJsonLogFileEntry(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonLogFileEntry.to_dict()
        createdError = InvalidJsonLogFileEntry.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonLogFileEntry)
        assert isinstance(createdError, JsonLogFileWriteError)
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
            InvalidJsonLogFileEntry.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFileEntry.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonLogFileEntry.to_json()
        createdError = InvalidJsonLogFileEntry.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonLogFileEntry)
        assert isinstance(createdError, JsonLogFileWriteError)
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
            InvalidJsonLogFileEntry.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFileEntry.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonLogFileEntry.to_bytes()
        createdError = InvalidJsonLogFileEntry.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonLogFileEntry)
        assert isinstance(createdError, JsonLogFileWriteError)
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
            InvalidJsonLogFileEntry.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFileEntry.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidJsonLogFileEntry.set_target_from_file, self.invalidJsonLogFileEntry.set_target_from_instance):
            self.invalidJsonLogFileEntry.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileEntry.targetId == 55
            assert self.invalidJsonLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileEntry.targetClassName == "CustomFile"
            assert self.invalidJsonLogFileEntry.targetClassId == 12
            assert self.invalidJsonLogFileEntry.targetClassCode == 0x120
            assert self.invalidJsonLogFileEntry.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileEntry.targetFileName == sourceFile.fileName
            assert self.invalidJsonLogFileEntry.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidJsonLogFileEntry.lock()
        assert self.invalidJsonLogFileEntry.set_target_from_file(sourceFile) == False
        assert self.invalidJsonLogFileEntry.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonLogFileEntry.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonLogFileEntry.update({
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
        assert self.invalidJsonLogFileEntry.targetFileSize == 88
        assert self.invalidJsonLogFileEntry.targetFilePath == "data/updated.log"
        assert self.invalidJsonLogFileEntry.targetFileName == "updated.log"
        assert self.invalidJsonLogFileEntry.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonLogFileEntry.targetId == 43
        assert self.invalidJsonLogFileEntry.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonLogFileEntry(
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
            description="instance of invalid json log file entry error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json log file entry error_identity",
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
                InvalidJsonLogFileEntry.__init_from_dict__(instance.to_dict()),
                InvalidJsonLogFileEntry.__init_from_json__(instance.to_json()),
                InvalidJsonLogFileEntry.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonLogFileEntry, FileEvent)
        assert isinstance(self.invalidJsonLogFileEntry, FileError)
        assert isinstance(self.invalidJsonLogFileEntry, FileOperationEvent)
        assert isinstance(self.invalidJsonLogFileEntry, FileOperationError)
        assert isinstance(self.invalidJsonLogFileEntry, FileWriteEvent)
        assert isinstance(self.invalidJsonLogFileEntry, FileWriteError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonFileEvent)
        assert isinstance(self.invalidJsonLogFileEntry, JsonFileError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonFileOperationError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonFileWriteError)
        assert isinstance(self.invalidJsonLogFileEntry, InvalidJsonFileData)
        assert isinstance(self.invalidJsonLogFileEntry, LogFileEvent)
        assert isinstance(self.invalidJsonLogFileEntry, LogFileError)
        assert isinstance(self.invalidJsonLogFileEntry, LogFileOperationError)
        assert isinstance(self.invalidJsonLogFileEntry, LogFileWriteError)
        assert isinstance(self.invalidJsonLogFileEntry, InvalidLogFileEntry)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileOperationError)
        assert isinstance(self.invalidJsonLogFileEntry, JsonLogFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.invalidJsonLogFileEntry.set_target_from_file, self.invalidJsonLogFileEntry.set_target_from_instance):
            self.invalidJsonLogFileEntry.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileEntry.targetJsonIsValid == True
            assert self.invalidJsonLogFileEntry.targetJsonRootType == "lines"
            assert self.invalidJsonLogFileEntry.targetJsonLength == 2

            checksum = self.invalidJsonLogFileEntry.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFileEntry.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonLogFileEntry()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFileEntry, attrName, newValue)
            assert getattr(self.invalidJsonLogFileEntry, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFileEntry, attrName, badValue)

            assert getattr(self.invalidJsonLogFileEntry, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFileEntry, attrName)
            assert getattr(self.invalidJsonLogFileEntry, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFileEntry, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFileEntry, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFileEntry.check_attributes_conformity() == False
            assert self.invalidJsonLogFileEntry.to_dict() == {}
            assert str(self.invalidJsonLogFileEntry) == "class not conform"

            setattr(self.invalidJsonLogFileEntry, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFileEntry.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonLogFileEntry.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonLogFileEntry.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFileEntry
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

        for setTarget in (self.invalidJsonLogFileEntry.set_target_from_file, self.invalidJsonLogFileEntry.set_target_from_instance):
            self.invalidJsonLogFileEntry.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFileEntry.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFileEntry.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFileEntry.targetLogIsValid == True
            assert self.invalidJsonLogFileEntry.targetLogEntryCount == 2
            assert self.invalidJsonLogFileEntry.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidJsonLogFileEntry.targetLogIsValid == False
            assert self.invalidJsonLogFileEntry.targetLogEntryCount == 2
            assert self.invalidJsonLogFileEntry.targetLogDamagedLineCount == 1

            checksum = self.invalidJsonLogFileEntry.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFileEntry.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidJsonLogFileEntry()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidJsonLogFileEntry(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFileEntry, attrName, newValue)
            assert getattr(self.invalidJsonLogFileEntry, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFileEntry, attrName, badValue)

            assert getattr(self.invalidJsonLogFileEntry, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFileEntry, attrName)
            assert getattr(self.invalidJsonLogFileEntry, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFileEntry, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFileEntry, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFileEntry.check_attributes_conformity() == False
            assert self.invalidJsonLogFileEntry.to_dict() == {}
            assert str(self.invalidJsonLogFileEntry) == "class not conform"

            setattr(self.invalidJsonLogFileEntry, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFileEntry.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidJsonLogFileEntry.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidJsonLogFileEntry.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidJsonLogFileEntry(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFileEntry
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.invalidJsonLogFileEntry.to_dict()
        checksum = self.invalidJsonLogFileEntry.checksum

        assert self.invalidJsonLogFileEntry.update("not_a_dict") == False
        assert self.invalidJsonLogFileEntry.update({"unknownKey": 1}) == False
        assert self.invalidJsonLogFileEntry.from_dict("not_a_dict") == False
        assert self.invalidJsonLogFileEntry.from_dict({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFileEntry.checksum == checksum

        with mock.patch.object(InvalidJsonFileData, "to_dict", return_value=False):
            assert self.invalidJsonLogFileEntry.to_dict() == {}
        with mock.patch.object(InvalidJsonFileData, "from_dict", return_value=False):
            assert self.invalidJsonLogFileEntry.from_dict(data) == False
        with mock.patch.object(InvalidJsonFileData, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonLogFileEntry.check_attributes_conformity() == False

        self.invalidJsonLogFileEntry.lock()
        assert self.invalidJsonLogFileEntry.update({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFileEntry.from_dict(data) == False