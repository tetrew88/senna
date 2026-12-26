"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFilePriority import *

class Test_failedChangeJsonLogFilePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeJsonLogFilePriority

            attribute:
                failedChangeJsonLogFilePriority: class to test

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
        self.failedChangeJsonLogFilePriority = FailedChangeJsonLogFilePriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileStateError",
            event="failed change json log file priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeJsonLogFilePriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeJsonLogFilePriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFilePriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeJsonLogFilePriority, FailedChangeJsonLogFilePriority)
        assert isinstance(self.failedChangeJsonLogFilePriority, FileStateError)
        assert isinstance(self.failedChangeJsonLogFilePriority, ClassStateError)
        assert isinstance(self.failedChangeJsonLogFilePriority, ClassStateEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, ClassError)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonLogFileError)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonLogFileEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, ClassEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, Error)
        assert isinstance(self.failedChangeJsonLogFilePriority, Event)
        assert isinstance(self.failedChangeJsonLogFilePriority, MainClass)
        assert isinstance(self.failedChangeJsonLogFilePriority, Exception)

        assert self.failedChangeJsonLogFilePriority.id == 1
        assert self.failedChangeJsonLogFilePriority.stateName == "priority"
        assert self.failedChangeJsonLogFilePriority.oldState == "1"
        assert self.failedChangeJsonLogFilePriority.newState == "3"
        assert self.failedChangeJsonLogFilePriority.targetId == 42
        assert self.failedChangeJsonLogFilePriority.eventType == "jsonLogFileStateError"
        assert self.failedChangeJsonLogFilePriority.event == "failed change json log file priority"
        assert self.failedChangeJsonLogFilePriority.eventCode == 500
        assert self.failedChangeJsonLogFilePriority.classType == "FailedChangeJsonLogFilePriority"
        assert self.failedChangeJsonLogFilePriority.className == "FailedChangeJsonLogFilePriority"
        assert self.failedChangeJsonLogFilePriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeJsonLogFilePriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStateError"
        assert defaultErr.event == "failed change json log file priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeJsonLogFilePriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeJsonLogFilePriority):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeJsonLogFilePriority.to_dict()
        createdError = FailedChangeJsonLogFilePriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeJsonLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonLogFilePriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeJsonLogFilePriority.to_json()
        createdError = FailedChangeJsonLogFilePriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeJsonLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonLogFilePriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeJsonLogFilePriority.to_bytes()
        createdError = FailedChangeJsonLogFilePriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeJsonLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonLogFilePriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeJsonLogFilePriority.set_target_from_file, self.failedChangeJsonLogFilePriority.set_target_from_instance):
            self.failedChangeJsonLogFilePriority.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonLogFilePriority.targetId == 55
            assert self.failedChangeJsonLogFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonLogFilePriority.targetClassName == "CustomFile"
            assert self.failedChangeJsonLogFilePriority.targetClassId == 12
            assert self.failedChangeJsonLogFilePriority.targetClassCode == 0x120
            assert self.failedChangeJsonLogFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonLogFilePriority.targetFileName == sourceFile.fileName
            assert self.failedChangeJsonLogFilePriority.targetFileSize == sourceFile.fileSize
            assert self.failedChangeJsonLogFilePriority.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeJsonLogFilePriority.targetId == 55
            assert self.failedChangeJsonLogFilePriority.targetFileSize == sourceFile.fileSize

        self.failedChangeJsonLogFilePriority.lock()
        assert self.failedChangeJsonLogFilePriority.set_target_from_file(sourceFile) == False
        assert self.failedChangeJsonLogFilePriority.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeJsonLogFilePriority.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeJsonLogFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeJsonLogFilePriority.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.failedChangeJsonLogFilePriority.targetFilePath == "data/updated.log"
        assert self.failedChangeJsonLogFilePriority.targetFileName == "updated.log"
        assert self.failedChangeJsonLogFilePriority.targetFileSize == 88
        assert self.failedChangeJsonLogFilePriority.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeJsonLogFilePriority.targetId == 43
        assert self.failedChangeJsonLogFilePriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeJsonLogFilePriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed change json log file priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFilePriority_identity",
            description="instance of failed change json log file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFilePriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change json log file priority error_identity",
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
                FailedChangeJsonLogFilePriority.__init_from_dict__(instance.to_dict()),
                FailedChangeJsonLogFilePriority.__init_from_json__(instance.to_json()),
                FailedChangeJsonLogFilePriority.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeJsonLogFilePriority, FileEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, FileError)
        assert isinstance(self.failedChangeJsonLogFilePriority, FileStateError)
        assert isinstance(self.failedChangeJsonLogFilePriority, FailedChangeFilePriority)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonFileEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonFileError)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonFileStateError)
        assert isinstance(self.failedChangeJsonLogFilePriority, FailedChangeJsonFilePriority)
        assert isinstance(self.failedChangeJsonLogFilePriority, LogFileEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, LogFileError)
        assert isinstance(self.failedChangeJsonLogFilePriority, LogFileStateError)
        assert isinstance(self.failedChangeJsonLogFilePriority, FailedChangeLogFilePriority)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonLogFileEvent)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonLogFileError)
        assert isinstance(self.failedChangeJsonLogFilePriority, JsonLogFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedChangeJsonLogFilePriority.set_target_from_file, self.failedChangeJsonLogFilePriority.set_target_from_instance):
            self.failedChangeJsonLogFilePriority.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonLogFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonLogFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonLogFilePriority.targetJsonIsValid == True
            assert self.failedChangeJsonLogFilePriority.targetJsonRootType == "lines"
            assert self.failedChangeJsonLogFilePriority.targetJsonLength == 2

            checksum = self.failedChangeJsonLogFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonLogFilePriority.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedChangeJsonLogFilePriority()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedChangeJsonLogFilePriority, attrName, newValue)
            assert getattr(self.failedChangeJsonLogFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonLogFilePriority, attrName, badValue)

            assert getattr(self.failedChangeJsonLogFilePriority, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeJsonLogFilePriority, attrName)
            assert getattr(self.failedChangeJsonLogFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonLogFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonLogFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonLogFilePriority.check_attributes_conformity() == False
            assert self.failedChangeJsonLogFilePriority.to_dict() == {}
            assert str(self.failedChangeJsonLogFilePriority) == "class not conform"

            setattr(self.failedChangeJsonLogFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeJsonLogFilePriority.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedChangeJsonLogFilePriority.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedChangeJsonLogFilePriority.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedChangeJsonLogFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonLogFilePriority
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

        for setTarget in (self.failedChangeJsonLogFilePriority.set_target_from_file, self.failedChangeJsonLogFilePriority.set_target_from_instance):
            self.failedChangeJsonLogFilePriority.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonLogFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonLogFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonLogFilePriority.targetLogIsValid == True
            assert self.failedChangeJsonLogFilePriority.targetLogEntryCount == 2
            assert self.failedChangeJsonLogFilePriority.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedChangeJsonLogFilePriority.targetLogIsValid == False
            assert self.failedChangeJsonLogFilePriority.targetLogEntryCount == 2
            assert self.failedChangeJsonLogFilePriority.targetLogDamagedLineCount == 1

            checksum = self.failedChangeJsonLogFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonLogFilePriority.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedChangeJsonLogFilePriority()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedChangeJsonLogFilePriority(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedChangeJsonLogFilePriority, attrName, newValue)
            assert getattr(self.failedChangeJsonLogFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonLogFilePriority, attrName, badValue)

            assert getattr(self.failedChangeJsonLogFilePriority, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeJsonLogFilePriority, attrName)
            assert getattr(self.failedChangeJsonLogFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonLogFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonLogFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonLogFilePriority.check_attributes_conformity() == False
            assert self.failedChangeJsonLogFilePriority.to_dict() == {}
            assert str(self.failedChangeJsonLogFilePriority) == "class not conform"

            setattr(self.failedChangeJsonLogFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeJsonLogFilePriority.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedChangeJsonLogFilePriority.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedChangeJsonLogFilePriority.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedChangeJsonLogFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonLogFilePriority
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedChangeJsonLogFilePriority.to_dict()
        checksum = self.failedChangeJsonLogFilePriority.checksum

        assert self.failedChangeJsonLogFilePriority.update("not_a_dict") == False
        assert self.failedChangeJsonLogFilePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeJsonLogFilePriority.from_dict("not_a_dict") == False
        assert self.failedChangeJsonLogFilePriority.from_dict({"targetLogIsValid": False}) == False
        assert self.failedChangeJsonLogFilePriority.checksum == checksum

        with mock.patch.object(FailedChangeJsonFilePriority, "to_dict", return_value=False):
            assert self.failedChangeJsonLogFilePriority.to_dict() == {}
        with mock.patch.object(FailedChangeJsonFilePriority, "from_dict", return_value=False):
            assert self.failedChangeJsonLogFilePriority.from_dict(data) == False
        with mock.patch.object(FailedChangeJsonFilePriority, "check_attributes_conformity", return_value=False):
            assert self.failedChangeJsonLogFilePriority.check_attributes_conformity() == False

        self.failedChangeJsonLogFilePriority.lock()
        assert self.failedChangeJsonLogFilePriority.update({"targetLogIsValid": False}) == False
        assert self.failedChangeJsonLogFilePriority.from_dict(data) == False