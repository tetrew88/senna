"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileUnlockedError import *

class Test_logFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the LogFileUnlockedError

            attribute:
                logFileUnlockedError: class to test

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
        self.logFileUnlockedError = LogFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileStateError",
            event="log file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileUnlockedError, LogFileUnlockedError)
        assert isinstance(self.logFileUnlockedError, FileStateError)
        assert isinstance(self.logFileUnlockedError, ClassStateError)
        assert isinstance(self.logFileUnlockedError, ClassStateEvent)
        assert isinstance(self.logFileUnlockedError, ClassError)
        assert isinstance(self.logFileUnlockedError, LogFileError)
        assert isinstance(self.logFileUnlockedError, LogFileEvent)
        assert isinstance(self.logFileUnlockedError, ClassEvent)
        assert isinstance(self.logFileUnlockedError, Error)
        assert isinstance(self.logFileUnlockedError, Event)
        assert isinstance(self.logFileUnlockedError, MainClass)
        assert isinstance(self.logFileUnlockedError, Exception)

        assert self.logFileUnlockedError.id == 1
        assert self.logFileUnlockedError.stateName == "readOnly"
        assert self.logFileUnlockedError.oldState == "False"
        assert self.logFileUnlockedError.newState == "True"
        assert self.logFileUnlockedError.targetId == 42
        assert self.logFileUnlockedError.eventType == "logFileStateError"
        assert self.logFileUnlockedError.event == "log file unlocked error"
        assert self.logFileUnlockedError.eventCode == 409
        assert self.logFileUnlockedError.classType == "LogFileUnlockedError"
        assert self.logFileUnlockedError.className == "LogFileUnlockedError"
        assert self.logFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "log file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            LogFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            LogFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            LogFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            LogFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileUnlockedError.to_dict()
        createdError = LogFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileUnlockedError.to_json()
        createdError = LogFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileUnlockedError.to_bytes()
        createdError = LogFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileUnlockedError.set_target_from_file, self.logFileUnlockedError.set_target_from_instance):
            self.logFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileUnlockedError.targetId == 55
            assert self.logFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.logFileUnlockedError.targetClassName == "CustomFile"
            assert self.logFileUnlockedError.targetClassId == 12
            assert self.logFileUnlockedError.targetClassCode == 0x120
            assert self.logFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.logFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.logFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.logFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileUnlockedError.targetId == 55
            assert self.logFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.logFileUnlockedError.lock()
        assert self.logFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.logFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileUnlockedError.update({
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.logFileUnlockedError.targetFilePath == "data/updated.log"
        assert self.logFileUnlockedError.targetFileName == "updated.log"
        assert self.logFileUnlockedError.targetFileSize == 88
        assert self.logFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileUnlockedError.targetId == 43
        assert self.logFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileStateError_identity",
            event="log file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of log file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file unlocked error_identity",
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
                LogFileUnlockedError.__init_from_dict__(instance.to_dict()),
                LogFileUnlockedError.__init_from_json__(instance.to_json()),
                LogFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileUnlockedError, FileEvent)
        assert isinstance(self.logFileUnlockedError, FileError)
        assert isinstance(self.logFileUnlockedError, FileStateError)
        assert isinstance(self.logFileUnlockedError, FileUnlockedError)
        assert isinstance(self.logFileUnlockedError, LogFileEvent)
        assert isinstance(self.logFileUnlockedError, LogFileError)
        assert isinstance(self.logFileUnlockedError, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileUnlockedError.set_target_from_file, self.logFileUnlockedError.set_target_from_instance):
            self.logFileUnlockedError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.logFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.logFileUnlockedError.targetLogIsValid == True
            assert self.logFileUnlockedError.targetLogEntryCount == 2
            assert self.logFileUnlockedError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileUnlockedError.targetLogIsValid == False
            assert self.logFileUnlockedError.targetLogEntryCount == 2
            assert self.logFileUnlockedError.targetLogDamagedLineCount == 1

            checksum = self.logFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileUnlockedError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileUnlockedError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileUnlockedError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileUnlockedError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileUnlockedError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileUnlockedError, attrName, newValue)
            assert getattr(self.logFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileUnlockedError, attrName, badValue)

            assert getattr(self.logFileUnlockedError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileUnlockedError, attrName)
            assert getattr(self.logFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.logFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.logFileUnlockedError.check_attributes_conformity() == False
            assert self.logFileUnlockedError.to_dict() == {}
            assert str(self.logFileUnlockedError) == "class not conform"

            setattr(self.logFileUnlockedError, f"_{attrName}", goodValue)
            assert self.logFileUnlockedError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileUnlockedError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileUnlockedError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileUnlockedError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileUnlockedError.to_dict()
        checksum = self.logFileUnlockedError.checksum

        assert self.logFileUnlockedError.update("not_a_dict") == False
        assert self.logFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.logFileUnlockedError.from_dict("not_a_dict") == False
        assert self.logFileUnlockedError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileUnlockedError.checksum == checksum

        with mock.patch.object(FileUnlockedError, "to_dict", return_value=False):
            assert self.logFileUnlockedError.to_dict() == {}
        with mock.patch.object(FileUnlockedError, "from_dict", return_value=False):
            assert self.logFileUnlockedError.from_dict(data) == False
        with mock.patch.object(FileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.logFileUnlockedError.check_attributes_conformity() == False

        self.logFileUnlockedError.lock()
        assert self.logFileUnlockedError.update({"targetLogIsValid": False}) == False
        assert self.logFileUnlockedError.from_dict(data) == False