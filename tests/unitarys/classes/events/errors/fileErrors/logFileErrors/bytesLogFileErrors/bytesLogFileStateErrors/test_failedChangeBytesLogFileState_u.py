"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFileState import *

class Test_failedChangeBytesLogFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeBytesLogFileState

            attribute:
                failedChangeBytesLogFileState: class to test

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
        self.failedChangeBytesLogFileState = FailedChangeBytesLogFileState(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileStateError",
            event="failed change bytes log file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeBytesLogFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeBytesLogFileState",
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
        assert isinstance(self.failedChangeBytesLogFileState, FailedChangeBytesLogFileState)
        assert isinstance(self.failedChangeBytesLogFileState, FileStateError)
        assert isinstance(self.failedChangeBytesLogFileState, ClassStateError)
        assert isinstance(self.failedChangeBytesLogFileState, ClassStateEvent)
        assert isinstance(self.failedChangeBytesLogFileState, ClassError)
        assert isinstance(self.failedChangeBytesLogFileState, BytesLogFileError)
        assert isinstance(self.failedChangeBytesLogFileState, BytesLogFileEvent)
        assert isinstance(self.failedChangeBytesLogFileState, ClassEvent)
        assert isinstance(self.failedChangeBytesLogFileState, Error)
        assert isinstance(self.failedChangeBytesLogFileState, Event)
        assert isinstance(self.failedChangeBytesLogFileState, MainClass)
        assert isinstance(self.failedChangeBytesLogFileState, Exception)

        assert self.failedChangeBytesLogFileState.id == 1
        assert self.failedChangeBytesLogFileState.stateName == "isActive"
        assert self.failedChangeBytesLogFileState.oldState == "True"
        assert self.failedChangeBytesLogFileState.newState == "False"
        assert self.failedChangeBytesLogFileState.targetId == 42
        assert self.failedChangeBytesLogFileState.eventType == "bytesLogFileStateError"
        assert self.failedChangeBytesLogFileState.event == "failed change bytes log file state"
        assert self.failedChangeBytesLogFileState.eventCode == 500
        assert self.failedChangeBytesLogFileState.classType == "FailedChangeBytesLogFileState"
        assert self.failedChangeBytesLogFileState.className == "FailedChangeBytesLogFileState"
        assert self.failedChangeBytesLogFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeBytesLogFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "failed change bytes log file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeBytesLogFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeBytesLogFileState):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeBytesLogFileState.to_dict()
        createdError = FailedChangeBytesLogFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeBytesLogFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesLogFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeBytesLogFileState.to_json()
        createdError = FailedChangeBytesLogFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeBytesLogFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesLogFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeBytesLogFileState.to_bytes()
        createdError = FailedChangeBytesLogFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeBytesLogFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesLogFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeBytesLogFileState.set_target_from_file, self.failedChangeBytesLogFileState.set_target_from_instance):
            self.failedChangeBytesLogFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesLogFileState.targetId == 55
            assert self.failedChangeBytesLogFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesLogFileState.targetClassName == "CustomFile"
            assert self.failedChangeBytesLogFileState.targetClassId == 12
            assert self.failedChangeBytesLogFileState.targetClassCode == 0x120
            assert self.failedChangeBytesLogFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesLogFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeBytesLogFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeBytesLogFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeBytesLogFileState.targetId == 55
            assert self.failedChangeBytesLogFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeBytesLogFileState.lock()
        assert self.failedChangeBytesLogFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeBytesLogFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeBytesLogFileState.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeBytesLogFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeBytesLogFileState.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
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
        assert self.failedChangeBytesLogFileState.targetFilePath == "data/updated.log"
        assert self.failedChangeBytesLogFileState.targetFileName == "updated.log"
        assert self.failedChangeBytesLogFileState.targetFileSize == 88
        assert self.failedChangeBytesLogFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeBytesLogFileState.targetId == 43
        assert self.failedChangeBytesLogFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeBytesLogFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed change bytes log file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change bytes log file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change bytes log file state error_identity",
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
                FailedChangeBytesLogFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeBytesLogFileState.__init_from_json__(instance.to_json()),
                FailedChangeBytesLogFileState.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeBytesLogFileState, FileEvent)
        assert isinstance(self.failedChangeBytesLogFileState, FileError)
        assert isinstance(self.failedChangeBytesLogFileState, FileStateError)
        assert isinstance(self.failedChangeBytesLogFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeBytesLogFileState, BytesFileEvent)
        assert isinstance(self.failedChangeBytesLogFileState, BytesFileError)
        assert isinstance(self.failedChangeBytesLogFileState, BytesFileStateError)
        assert isinstance(self.failedChangeBytesLogFileState, FailedChangeBytesFileState)
        assert isinstance(self.failedChangeBytesLogFileState, LogFileEvent)
        assert isinstance(self.failedChangeBytesLogFileState, LogFileError)
        assert isinstance(self.failedChangeBytesLogFileState, LogFileStateError)
        assert isinstance(self.failedChangeBytesLogFileState, FailedChangeLogFileState)
        assert isinstance(self.failedChangeBytesLogFileState, BytesLogFileEvent)
        assert isinstance(self.failedChangeBytesLogFileState, BytesLogFileError)
        assert isinstance(self.failedChangeBytesLogFileState, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedChangeBytesLogFileState.set_target_from_file, self.failedChangeBytesLogFileState.set_target_from_instance):
            self.failedChangeBytesLogFileState.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesLogFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesLogFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesLogFileState.targetBytesIsAnalyzed == True
            assert self.failedChangeBytesLogFileState.targetBytesFormat == "png"
            assert self.failedChangeBytesLogFileState.targetBytesIsBinary == True

            checksum = self.failedChangeBytesLogFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeBytesLogFileState.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedChangeBytesLogFileState()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedChangeBytesLogFileState, attrName, newValue)
            assert getattr(self.failedChangeBytesLogFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeBytesLogFileState, attrName, badValue)

            assert getattr(self.failedChangeBytesLogFileState, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeBytesLogFileState, attrName)
            assert getattr(self.failedChangeBytesLogFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeBytesLogFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeBytesLogFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeBytesLogFileState.check_attributes_conformity() == False
            assert self.failedChangeBytesLogFileState.to_dict() == {}
            assert str(self.failedChangeBytesLogFileState) == "class not conform"

            setattr(self.failedChangeBytesLogFileState, f"_{attrName}", goodValue)
            assert self.failedChangeBytesLogFileState.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedChangeBytesLogFileState.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedChangeBytesLogFileState.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedChangeBytesLogFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeBytesLogFileState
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

        for setTarget in (self.failedChangeBytesLogFileState.set_target_from_file, self.failedChangeBytesLogFileState.set_target_from_instance):
            self.failedChangeBytesLogFileState.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesLogFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesLogFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesLogFileState.targetLogIsValid == True
            assert self.failedChangeBytesLogFileState.targetLogEntryCount == 2
            assert self.failedChangeBytesLogFileState.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedChangeBytesLogFileState.targetLogIsValid == False
            assert self.failedChangeBytesLogFileState.targetLogEntryCount == 2
            assert self.failedChangeBytesLogFileState.targetLogDamagedLineCount == 1

            checksum = self.failedChangeBytesLogFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeBytesLogFileState.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedChangeBytesLogFileState()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedChangeBytesLogFileState(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedChangeBytesLogFileState, attrName, newValue)
            assert getattr(self.failedChangeBytesLogFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeBytesLogFileState, attrName, badValue)

            assert getattr(self.failedChangeBytesLogFileState, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeBytesLogFileState, attrName)
            assert getattr(self.failedChangeBytesLogFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeBytesLogFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeBytesLogFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeBytesLogFileState.check_attributes_conformity() == False
            assert self.failedChangeBytesLogFileState.to_dict() == {}
            assert str(self.failedChangeBytesLogFileState) == "class not conform"

            setattr(self.failedChangeBytesLogFileState, f"_{attrName}", goodValue)
            assert self.failedChangeBytesLogFileState.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedChangeBytesLogFileState.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedChangeBytesLogFileState.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedChangeBytesLogFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeBytesLogFileState
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedChangeBytesLogFileState.to_dict()
        checksum = self.failedChangeBytesLogFileState.checksum

        assert self.failedChangeBytesLogFileState.update("not_a_dict") == False
        assert self.failedChangeBytesLogFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeBytesLogFileState.from_dict("not_a_dict") == False
        assert self.failedChangeBytesLogFileState.from_dict({"targetLogIsValid": False}) == False
        assert self.failedChangeBytesLogFileState.checksum == checksum

        with mock.patch.object(FailedChangeBytesFileState, "to_dict", return_value=False):
            assert self.failedChangeBytesLogFileState.to_dict() == {}
        with mock.patch.object(FailedChangeBytesFileState, "from_dict", return_value=False):
            assert self.failedChangeBytesLogFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeBytesFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeBytesLogFileState.check_attributes_conformity() == False

        self.failedChangeBytesLogFileState.lock()
        assert self.failedChangeBytesLogFileState.update({"targetLogIsValid": False}) == False
        assert self.failedChangeBytesLogFileState.from_dict(data) == False