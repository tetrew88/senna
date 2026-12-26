"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFileState import *

class Test_failedChangeLogFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeLogFileState

            attribute:
                failedChangeLogFileState: class to test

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
        self.failedChangeLogFileState = FailedChangeLogFileState(
            id=1,
            stateName="isActive",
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
            event="failed change log file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeLogFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeLogFileState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFileStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeLogFileState, FailedChangeLogFileState)
        assert isinstance(self.failedChangeLogFileState, FileStateError)
        assert isinstance(self.failedChangeLogFileState, ClassStateError)
        assert isinstance(self.failedChangeLogFileState, ClassStateEvent)
        assert isinstance(self.failedChangeLogFileState, ClassError)
        assert isinstance(self.failedChangeLogFileState, LogFileError)
        assert isinstance(self.failedChangeLogFileState, LogFileEvent)
        assert isinstance(self.failedChangeLogFileState, ClassEvent)
        assert isinstance(self.failedChangeLogFileState, Error)
        assert isinstance(self.failedChangeLogFileState, Event)
        assert isinstance(self.failedChangeLogFileState, MainClass)
        assert isinstance(self.failedChangeLogFileState, Exception)

        assert self.failedChangeLogFileState.id == 1
        assert self.failedChangeLogFileState.stateName == "isActive"
        assert self.failedChangeLogFileState.oldState == "True"
        assert self.failedChangeLogFileState.newState == "False"
        assert self.failedChangeLogFileState.targetId == 42
        assert self.failedChangeLogFileState.eventType == "logFileStateError"
        assert self.failedChangeLogFileState.event == "failed change log file state"
        assert self.failedChangeLogFileState.eventCode == 500
        assert self.failedChangeLogFileState.classType == "FailedChangeLogFileState"
        assert self.failedChangeLogFileState.className == "FailedChangeLogFileState"
        assert self.failedChangeLogFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeLogFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "failed change log file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeLogFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeLogFileState):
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
            FailedChangeLogFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeLogFileState.to_dict()
        createdError = FailedChangeLogFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeLogFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeLogFileState.to_json()
        createdError = FailedChangeLogFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeLogFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeLogFileState.to_bytes()
        createdError = FailedChangeLogFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeLogFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeLogFileState.set_target_from_file, self.failedChangeLogFileState.set_target_from_instance):
            self.failedChangeLogFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeLogFileState.targetId == 55
            assert self.failedChangeLogFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeLogFileState.targetClassName == "CustomFile"
            assert self.failedChangeLogFileState.targetClassId == 12
            assert self.failedChangeLogFileState.targetClassCode == 0x120
            assert self.failedChangeLogFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeLogFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeLogFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeLogFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeLogFileState.targetId == 55
            assert self.failedChangeLogFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeLogFileState.lock()
        assert self.failedChangeLogFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeLogFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeLogFileState.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeLogFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeLogFileState.update({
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
        assert self.failedChangeLogFileState.targetFilePath == "data/updated.log"
        assert self.failedChangeLogFileState.targetFileName == "updated.log"
        assert self.failedChangeLogFileState.targetFileSize == 88
        assert self.failedChangeLogFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeLogFileState.targetId == 43
        assert self.failedChangeLogFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeLogFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="failed change log file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change log file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change log file state error_identity",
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
                FailedChangeLogFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeLogFileState.__init_from_json__(instance.to_json()),
                FailedChangeLogFileState.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeLogFileState, FileEvent)
        assert isinstance(self.failedChangeLogFileState, FileError)
        assert isinstance(self.failedChangeLogFileState, FileStateError)
        assert isinstance(self.failedChangeLogFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeLogFileState, LogFileEvent)
        assert isinstance(self.failedChangeLogFileState, LogFileError)
        assert isinstance(self.failedChangeLogFileState, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeLogFileState.set_target_from_file, self.failedChangeLogFileState.set_target_from_instance):
            self.failedChangeLogFileState.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeLogFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeLogFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeLogFileState.targetLogIsValid == True
            assert self.failedChangeLogFileState.targetLogEntryCount == 2
            assert self.failedChangeLogFileState.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedChangeLogFileState.targetLogIsValid == False
            assert self.failedChangeLogFileState.targetLogEntryCount == 2
            assert self.failedChangeLogFileState.targetLogDamagedLineCount == 1

            checksum = self.failedChangeLogFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeLogFileState.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedChangeLogFileState()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedChangeLogFileState(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeLogFileState(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedChangeLogFileState(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedChangeLogFileState, attrName, newValue)
            assert getattr(self.failedChangeLogFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeLogFileState, attrName, badValue)

            assert getattr(self.failedChangeLogFileState, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeLogFileState, attrName)
            assert getattr(self.failedChangeLogFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeLogFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeLogFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeLogFileState.check_attributes_conformity() == False
            assert self.failedChangeLogFileState.to_dict() == {}
            assert str(self.failedChangeLogFileState) == "class not conform"

            setattr(self.failedChangeLogFileState, f"_{attrName}", goodValue)
            assert self.failedChangeLogFileState.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedChangeLogFileState.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedChangeLogFileState.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedChangeLogFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeLogFileState
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedChangeLogFileState.to_dict()
        checksum = self.failedChangeLogFileState.checksum

        assert self.failedChangeLogFileState.update("not_a_dict") == False
        assert self.failedChangeLogFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeLogFileState.from_dict("not_a_dict") == False
        assert self.failedChangeLogFileState.from_dict({"targetLogIsValid": False}) == False
        assert self.failedChangeLogFileState.checksum == checksum

        with mock.patch.object(FailedChangeFileState, "to_dict", return_value=False):
            assert self.failedChangeLogFileState.to_dict() == {}
        with mock.patch.object(FailedChangeFileState, "from_dict", return_value=False):
            assert self.failedChangeLogFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeLogFileState.check_attributes_conformity() == False

        self.failedChangeLogFileState.lock()
        assert self.failedChangeLogFileState.update({"targetLogIsValid": False}) == False
        assert self.failedChangeLogFileState.from_dict(data) == False