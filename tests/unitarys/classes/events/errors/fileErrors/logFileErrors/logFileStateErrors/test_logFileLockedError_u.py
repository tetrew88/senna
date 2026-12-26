"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileLockedError import *

class Test_logFileLockedError_u(unittest.TestCase):
    """
        testing class of the LogFileLockedError

            attribute:
                logFileLockedError: class to test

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
        self.logFileLockedError = LogFileLockedError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="log file locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileLockedError, LogFileLockedError)
        assert isinstance(self.logFileLockedError, FileStateError)
        assert isinstance(self.logFileLockedError, ClassStateError)
        assert isinstance(self.logFileLockedError, ClassStateEvent)
        assert isinstance(self.logFileLockedError, ClassError)
        assert isinstance(self.logFileLockedError, LogFileError)
        assert isinstance(self.logFileLockedError, LogFileEvent)
        assert isinstance(self.logFileLockedError, ClassEvent)
        assert isinstance(self.logFileLockedError, Error)
        assert isinstance(self.logFileLockedError, Event)
        assert isinstance(self.logFileLockedError, MainClass)
        assert isinstance(self.logFileLockedError, Exception)

        assert self.logFileLockedError.id == 1
        assert self.logFileLockedError.stateName == "readOnly"
        assert self.logFileLockedError.oldState == "True"
        assert self.logFileLockedError.newState == "False"
        assert self.logFileLockedError.targetId == 42
        assert self.logFileLockedError.eventType == "logFileStateError"
        assert self.logFileLockedError.event == "log file locked error"
        assert self.logFileLockedError.eventCode == 423
        assert self.logFileLockedError.classType == "LogFileLockedError"
        assert self.logFileLockedError.className == "LogFileLockedError"
        assert self.logFileLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "log file locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileLockedError):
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
            LogFileLockedError(stateName=123)
        with self.assertRaises(TypeError):
            LogFileLockedError(oldState=123)
        with self.assertRaises(TypeError):
            LogFileLockedError(newState=123)
        with self.assertRaises(TypeError):
            LogFileLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileLockedError.to_dict()
        createdError = LogFileLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileLockedError.to_json()
        createdError = LogFileLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileLockedError.to_bytes()
        createdError = LogFileLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileLockedError.set_target_from_file, self.logFileLockedError.set_target_from_instance):
            self.logFileLockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileLockedError.targetId == 55
            assert self.logFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.logFileLockedError.targetClassName == "CustomFile"
            assert self.logFileLockedError.targetClassId == 12
            assert self.logFileLockedError.targetClassCode == 0x120
            assert self.logFileLockedError.targetFilePath == sourceFile.filePath
            assert self.logFileLockedError.targetFileName == sourceFile.fileName
            assert self.logFileLockedError.targetFileSize == sourceFile.fileSize
            assert self.logFileLockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileLockedError.targetId == 55
            assert self.logFileLockedError.targetFileSize == sourceFile.fileSize

        self.logFileLockedError.lock()
        assert self.logFileLockedError.set_target_from_file(sourceFile) == False
        assert self.logFileLockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileLockedError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileLockedError.update({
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
        assert self.logFileLockedError.targetFilePath == "data/updated.log"
        assert self.logFileLockedError.targetFileName == "updated.log"
        assert self.logFileLockedError.targetFileSize == 88
        assert self.logFileLockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileLockedError.targetId == 43
        assert self.logFileLockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileLockedError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="log file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of log file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file locked error_identity",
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
                LogFileLockedError.__init_from_dict__(instance.to_dict()),
                LogFileLockedError.__init_from_json__(instance.to_json()),
                LogFileLockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileLockedError, FileEvent)
        assert isinstance(self.logFileLockedError, FileError)
        assert isinstance(self.logFileLockedError, FileStateError)
        assert isinstance(self.logFileLockedError, FileLockedError)
        assert isinstance(self.logFileLockedError, LogFileEvent)
        assert isinstance(self.logFileLockedError, LogFileError)
        assert isinstance(self.logFileLockedError, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileLockedError.set_target_from_file, self.logFileLockedError.set_target_from_instance):
            self.logFileLockedError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.logFileLockedError.targetFilePath == sourceFile.filePath
            assert self.logFileLockedError.targetLogIsValid == True
            assert self.logFileLockedError.targetLogEntryCount == 2
            assert self.logFileLockedError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileLockedError.targetLogIsValid == False
            assert self.logFileLockedError.targetLogEntryCount == 2
            assert self.logFileLockedError.targetLogDamagedLineCount == 1

            checksum = self.logFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileLockedError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileLockedError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileLockedError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileLockedError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileLockedError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileLockedError, attrName, newValue)
            assert getattr(self.logFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileLockedError, attrName, badValue)

            assert getattr(self.logFileLockedError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileLockedError, attrName)
            assert getattr(self.logFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.logFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.logFileLockedError.check_attributes_conformity() == False
            assert self.logFileLockedError.to_dict() == {}
            assert str(self.logFileLockedError) == "class not conform"

            setattr(self.logFileLockedError, f"_{attrName}", goodValue)
            assert self.logFileLockedError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileLockedError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileLockedError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileLockedError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileLockedError.to_dict()
        checksum = self.logFileLockedError.checksum

        assert self.logFileLockedError.update("not_a_dict") == False
        assert self.logFileLockedError.update({"unknownKey": 1}) == False
        assert self.logFileLockedError.from_dict("not_a_dict") == False
        assert self.logFileLockedError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileLockedError.checksum == checksum

        with mock.patch.object(FileLockedError, "to_dict", return_value=False):
            assert self.logFileLockedError.to_dict() == {}
        with mock.patch.object(FileLockedError, "from_dict", return_value=False):
            assert self.logFileLockedError.from_dict(data) == False
        with mock.patch.object(FileLockedError, "check_attributes_conformity", return_value=False):
            assert self.logFileLockedError.check_attributes_conformity() == False

        self.logFileLockedError.lock()
        assert self.logFileLockedError.update({"targetLogIsValid": False}) == False
        assert self.logFileLockedError.from_dict(data) == False