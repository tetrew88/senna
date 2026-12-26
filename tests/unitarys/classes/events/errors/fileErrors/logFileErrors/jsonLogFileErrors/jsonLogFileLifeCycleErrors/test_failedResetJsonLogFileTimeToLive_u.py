"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedResetJsonLogFileTimeToLive import *

class Test_failedResetJsonLogFileTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetJsonLogFileTimeToLive

            attribute:
                failedResetJsonLogFileTimeToLive: class to test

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
        self.failedResetJsonLogFileTimeToLive = FailedResetJsonLogFileTimeToLive(
            id=1,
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
            eventType="jsonLogFileLifeCycleError",
            event="failed reset json log file time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedResetJsonLogFileTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedResetJsonLogFileTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedResetFileTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FailedResetJsonLogFileTimeToLive)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, ClassError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonLogFileError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonLogFileEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, ClassEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, Error)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, Event)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, MainClass)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, Exception)

        assert self.failedResetJsonLogFileTimeToLive.id == 1
        assert self.failedResetJsonLogFileTimeToLive.targetId == 42
        assert self.failedResetJsonLogFileTimeToLive.eventType == "jsonLogFileLifeCycleError"
        assert self.failedResetJsonLogFileTimeToLive.event == "failed reset json log file time to live"
        assert self.failedResetJsonLogFileTimeToLive.eventCode == 500
        assert self.failedResetJsonLogFileTimeToLive.classType == "FailedResetJsonLogFileTimeToLive"
        assert self.failedResetJsonLogFileTimeToLive.className == "FailedResetJsonLogFileTimeToLive"
        assert self.failedResetJsonLogFileTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedResetJsonLogFileTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileLifeCycleError"
        assert defaultErr.event == "failed reset json log file time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedResetJsonLogFileTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedResetJsonLogFileTimeToLive):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedResetJsonLogFileTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedResetJsonLogFileTimeToLive.to_dict()
        createdError = FailedResetJsonLogFileTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedResetJsonLogFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetJsonLogFileTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedResetJsonLogFileTimeToLive.to_json()
        createdError = FailedResetJsonLogFileTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedResetJsonLogFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetJsonLogFileTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedResetJsonLogFileTimeToLive.to_bytes()
        createdError = FailedResetJsonLogFileTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedResetJsonLogFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetJsonLogFileTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedResetJsonLogFileTimeToLive.set_target_from_file, self.failedResetJsonLogFileTimeToLive.set_target_from_instance):
            self.failedResetJsonLogFileTimeToLive.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedResetJsonLogFileTimeToLive.targetId == 55
            assert self.failedResetJsonLogFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetJsonLogFileTimeToLive.targetClassName == "CustomFile"
            assert self.failedResetJsonLogFileTimeToLive.targetClassId == 12
            assert self.failedResetJsonLogFileTimeToLive.targetClassCode == 0x120
            assert self.failedResetJsonLogFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetJsonLogFileTimeToLive.targetFileName == sourceFile.fileName
            assert self.failedResetJsonLogFileTimeToLive.targetFileSize == sourceFile.fileSize
            assert self.failedResetJsonLogFileTimeToLive.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedResetJsonLogFileTimeToLive.targetId == 55
            assert self.failedResetJsonLogFileTimeToLive.targetFileSize == sourceFile.fileSize

        self.failedResetJsonLogFileTimeToLive.lock()
        assert self.failedResetJsonLogFileTimeToLive.set_target_from_file(sourceFile) == False
        assert self.failedResetJsonLogFileTimeToLive.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedResetJsonLogFileTimeToLive.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedResetJsonLogFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedResetJsonLogFileTimeToLive.update({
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
        assert self.failedResetJsonLogFileTimeToLive.targetFilePath == "data/updated.log"
        assert self.failedResetJsonLogFileTimeToLive.targetFileName == "updated.log"
        assert self.failedResetJsonLogFileTimeToLive.targetFileSize == 88
        assert self.failedResetJsonLogFileTimeToLive.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedResetJsonLogFileTimeToLive.targetId == 43
        assert self.failedResetJsonLogFileTimeToLive.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedResetJsonLogFileTimeToLive(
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
            eventType="fileLifeCycleError_identity",
            event="failed reset json log file time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedResetFileTimeToLive_identity",
            description="instance of failed reset json log file time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedResetFileTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed reset json log file time to live error_identity",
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
                FailedResetJsonLogFileTimeToLive.__init_from_dict__(instance.to_dict()),
                FailedResetJsonLogFileTimeToLive.__init_from_json__(instance.to_json()),
                FailedResetJsonLogFileTimeToLive.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FileEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FileError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FailedResetFileTimeToLive)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonFileEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonFileError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonFileLifeCycleError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FailedResetJsonFileTimeToLive)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, LogFileEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, LogFileError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, LogFileLifeCycleError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, FailedResetLogFileTimeToLive)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonLogFileEvent)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonLogFileError)
        assert isinstance(self.failedResetJsonLogFileTimeToLive, JsonLogFileLifeCycleError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedResetJsonLogFileTimeToLive.set_target_from_file, self.failedResetJsonLogFileTimeToLive.set_target_from_instance):
            self.failedResetJsonLogFileTimeToLive.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedResetJsonLogFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetJsonLogFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetJsonLogFileTimeToLive.targetJsonIsValid == True
            assert self.failedResetJsonLogFileTimeToLive.targetJsonRootType == "lines"
            assert self.failedResetJsonLogFileTimeToLive.targetJsonLength == 2

            checksum = self.failedResetJsonLogFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedResetJsonLogFileTimeToLive.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedResetJsonLogFileTimeToLive()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedResetJsonLogFileTimeToLive, attrName, newValue)
            assert getattr(self.failedResetJsonLogFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetJsonLogFileTimeToLive, attrName, badValue)

            assert getattr(self.failedResetJsonLogFileTimeToLive, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedResetJsonLogFileTimeToLive, attrName)
            assert getattr(self.failedResetJsonLogFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedResetJsonLogFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedResetJsonLogFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedResetJsonLogFileTimeToLive.check_attributes_conformity() == False
            assert self.failedResetJsonLogFileTimeToLive.to_dict() == {}
            assert str(self.failedResetJsonLogFileTimeToLive) == "class not conform"

            setattr(self.failedResetJsonLogFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedResetJsonLogFileTimeToLive.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedResetJsonLogFileTimeToLive.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedResetJsonLogFileTimeToLive.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedResetJsonLogFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedResetJsonLogFileTimeToLive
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

        for setTarget in (self.failedResetJsonLogFileTimeToLive.set_target_from_file, self.failedResetJsonLogFileTimeToLive.set_target_from_instance):
            self.failedResetJsonLogFileTimeToLive.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedResetJsonLogFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetJsonLogFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetJsonLogFileTimeToLive.targetLogIsValid == True
            assert self.failedResetJsonLogFileTimeToLive.targetLogEntryCount == 2
            assert self.failedResetJsonLogFileTimeToLive.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedResetJsonLogFileTimeToLive.targetLogIsValid == False
            assert self.failedResetJsonLogFileTimeToLive.targetLogEntryCount == 2
            assert self.failedResetJsonLogFileTimeToLive.targetLogDamagedLineCount == 1

            checksum = self.failedResetJsonLogFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedResetJsonLogFileTimeToLive.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedResetJsonLogFileTimeToLive()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedResetJsonLogFileTimeToLive(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedResetJsonLogFileTimeToLive, attrName, newValue)
            assert getattr(self.failedResetJsonLogFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetJsonLogFileTimeToLive, attrName, badValue)

            assert getattr(self.failedResetJsonLogFileTimeToLive, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedResetJsonLogFileTimeToLive, attrName)
            assert getattr(self.failedResetJsonLogFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedResetJsonLogFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedResetJsonLogFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedResetJsonLogFileTimeToLive.check_attributes_conformity() == False
            assert self.failedResetJsonLogFileTimeToLive.to_dict() == {}
            assert str(self.failedResetJsonLogFileTimeToLive) == "class not conform"

            setattr(self.failedResetJsonLogFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedResetJsonLogFileTimeToLive.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedResetJsonLogFileTimeToLive.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedResetJsonLogFileTimeToLive.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedResetJsonLogFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedResetJsonLogFileTimeToLive
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedResetJsonLogFileTimeToLive.to_dict()
        checksum = self.failedResetJsonLogFileTimeToLive.checksum

        assert self.failedResetJsonLogFileTimeToLive.update("not_a_dict") == False
        assert self.failedResetJsonLogFileTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetJsonLogFileTimeToLive.from_dict("not_a_dict") == False
        assert self.failedResetJsonLogFileTimeToLive.from_dict({"targetLogIsValid": False}) == False
        assert self.failedResetJsonLogFileTimeToLive.checksum == checksum

        with mock.patch.object(FailedResetJsonFileTimeToLive, "to_dict", return_value=False):
            assert self.failedResetJsonLogFileTimeToLive.to_dict() == {}
        with mock.patch.object(FailedResetJsonFileTimeToLive, "from_dict", return_value=False):
            assert self.failedResetJsonLogFileTimeToLive.from_dict(data) == False
        with mock.patch.object(FailedResetJsonFileTimeToLive, "check_attributes_conformity", return_value=False):
            assert self.failedResetJsonLogFileTimeToLive.check_attributes_conformity() == False

        self.failedResetJsonLogFileTimeToLive.lock()
        assert self.failedResetJsonLogFileTimeToLive.update({"targetLogIsValid": False}) == False
        assert self.failedResetJsonLogFileTimeToLive.from_dict(data) == False