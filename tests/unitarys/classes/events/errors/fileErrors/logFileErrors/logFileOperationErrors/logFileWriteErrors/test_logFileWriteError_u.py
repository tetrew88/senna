"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.logFileWriteError import *

class Test_logFileWriteError_u(unittest.TestCase):
    """
        testing class of the LogFileWriteError

            attribute:
                logFileWriteError: class to test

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
        self.logFileWriteError = LogFileWriteError(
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
            event="log file write error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileWriteError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileWriteError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileWriteError, LogFileWriteError)
        assert isinstance(self.logFileWriteError, FileWriteEvent)
        assert isinstance(self.logFileWriteError, FileOperationError)
        assert isinstance(self.logFileWriteError, FileOperationEvent)
        assert isinstance(self.logFileWriteError, LogFileError)
        assert isinstance(self.logFileWriteError, LogFileEvent)
        assert isinstance(self.logFileWriteError, ClassError)
        assert isinstance(self.logFileWriteError, ClassEvent)
        assert isinstance(self.logFileWriteError, Error)
        assert isinstance(self.logFileWriteError, Event)
        assert isinstance(self.logFileWriteError, MainClass)
        assert isinstance(self.logFileWriteError, Exception)

        assert self.logFileWriteError.id == 1
        assert self.logFileWriteError.targetFilePath == "data/report.log"
        assert self.logFileWriteError.fileAction == "write"
        assert self.logFileWriteError.targetId == 42
        assert self.logFileWriteError.eventType == "logFileWriteError"
        assert self.logFileWriteError.event == "log file write error"
        assert self.logFileWriteError.eventCode == 500
        assert self.logFileWriteError.classType == "LogFileWriteError"
        assert self.logFileWriteError.className == "LogFileWriteError"
        assert self.logFileWriteError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileWriteError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileWriteError"
        assert defaultErr.event == "log file write error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileWriteError"
        assert defaultErr.isConform == True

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
            LogFileWriteError(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileWriteError(fileAction=123)
        with self.assertRaises(TypeError):
            LogFileWriteError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileWriteError.to_dict()
        createdError = LogFileWriteError.__init_from_dict__(validDict)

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
            LogFileWriteError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileWriteError.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileWriteError.to_json()
        createdError = LogFileWriteError.__init_from_json__(validJson)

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
            LogFileWriteError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileWriteError.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileWriteError.to_bytes()
        createdError = LogFileWriteError.__init_from_bytes__(validBytes)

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
            LogFileWriteError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileWriteError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileWriteError.set_target_from_file, self.logFileWriteError.set_target_from_instance):
            self.logFileWriteError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileWriteError.targetId == 55
            assert self.logFileWriteError.targetClassUuid == sourceFile.uuid
            assert self.logFileWriteError.targetClassName == "CustomFile"
            assert self.logFileWriteError.targetClassId == 12
            assert self.logFileWriteError.targetClassCode == 0x120
            assert self.logFileWriteError.targetFileSize == sourceFile.fileSize
            assert self.logFileWriteError.targetFilePath == sourceFile.filePath
            assert self.logFileWriteError.targetFileName == sourceFile.fileName
            assert self.logFileWriteError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.logFileWriteError.lock()
        assert self.logFileWriteError.set_target_from_file(sourceFile) == False
        assert self.logFileWriteError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileWriteError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileWriteError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileWriteError.update({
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
        assert self.logFileWriteError.targetFileSize == 88
        assert self.logFileWriteError.targetFilePath == "data/updated.log"
        assert self.logFileWriteError.targetFileName == "updated.log"
        assert self.logFileWriteError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileWriteError.targetId == 43
        assert self.logFileWriteError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileWriteError(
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
            event="log file write error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileWriteError_identity",
            description="instance of log file write error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file write error_identity",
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
                LogFileWriteError.__init_from_dict__(instance.to_dict()),
                LogFileWriteError.__init_from_json__(instance.to_json()),
                LogFileWriteError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileWriteError, FileEvent)
        assert isinstance(self.logFileWriteError, FileError)
        assert isinstance(self.logFileWriteError, FileOperationEvent)
        assert isinstance(self.logFileWriteError, FileOperationError)
        assert isinstance(self.logFileWriteError, FileWriteEvent)
        assert isinstance(self.logFileWriteError, FileWriteError)
        assert isinstance(self.logFileWriteError, LogFileEvent)
        assert isinstance(self.logFileWriteError, LogFileError)
        assert isinstance(self.logFileWriteError, LogFileOperationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileWriteError.set_target_from_file, self.logFileWriteError.set_target_from_instance):
            self.logFileWriteError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileWriteError.targetClassUuid == sourceFile.uuid
            assert self.logFileWriteError.targetFilePath == sourceFile.filePath
            assert self.logFileWriteError.targetLogIsValid == True
            assert self.logFileWriteError.targetLogEntryCount == 2
            assert self.logFileWriteError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileWriteError.targetLogIsValid == False
            assert self.logFileWriteError.targetLogEntryCount == 2
            assert self.logFileWriteError.targetLogDamagedLineCount == 1

            checksum = self.logFileWriteError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileWriteError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileWriteError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileWriteError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileWriteError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileWriteError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileWriteError, attrName, newValue)
            assert getattr(self.logFileWriteError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileWriteError, attrName, badValue)

            assert getattr(self.logFileWriteError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileWriteError, attrName)
            assert getattr(self.logFileWriteError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileWriteError, f"_{attrName}", badValue)
            assert getattr(self.logFileWriteError, f"check_{attrName}_conformity")() == False
            assert self.logFileWriteError.check_attributes_conformity() == False
            assert self.logFileWriteError.to_dict() == {}
            assert str(self.logFileWriteError) == "class not conform"

            setattr(self.logFileWriteError, f"_{attrName}", goodValue)
            assert self.logFileWriteError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileWriteError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileWriteError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileWriteError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileWriteError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileWriteError.to_dict()
        checksum = self.logFileWriteError.checksum

        assert self.logFileWriteError.update("not_a_dict") == False
        assert self.logFileWriteError.update({"unknownKey": 1}) == False
        assert self.logFileWriteError.from_dict("not_a_dict") == False
        assert self.logFileWriteError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileWriteError.checksum == checksum

        with mock.patch.object(FileWriteError, "to_dict", return_value=False):
            assert self.logFileWriteError.to_dict() == {}
        with mock.patch.object(FileWriteError, "from_dict", return_value=False):
            assert self.logFileWriteError.from_dict(data) == False
        with mock.patch.object(FileWriteError, "check_attributes_conformity", return_value=False):
            assert self.logFileWriteError.check_attributes_conformity() == False

        self.logFileWriteError.lock()
        assert self.logFileWriteError.update({"targetLogIsValid": False}) == False
        assert self.logFileWriteError.from_dict(data) == False