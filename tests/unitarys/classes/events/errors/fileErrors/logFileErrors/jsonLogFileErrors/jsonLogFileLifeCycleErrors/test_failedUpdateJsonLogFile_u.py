"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFile import *

class Test_failedUpdateJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFile

            attribute:
                failedUpdateJsonLogFile: class to test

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
        self.failedUpdateJsonLogFile = FailedUpdateJsonLogFile(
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
            event="failed update json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonLogFile, FailedUpdateJsonLogFile)
        assert isinstance(self.failedUpdateJsonLogFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateJsonLogFile, ClassLifeCycleError)
        assert isinstance(self.failedUpdateJsonLogFile, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateJsonLogFile, ClassError)
        assert isinstance(self.failedUpdateJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFile, ClassEvent)
        assert isinstance(self.failedUpdateJsonLogFile, Error)
        assert isinstance(self.failedUpdateJsonLogFile, Event)
        assert isinstance(self.failedUpdateJsonLogFile, MainClass)
        assert isinstance(self.failedUpdateJsonLogFile, Exception)

        assert self.failedUpdateJsonLogFile.id == 1
        assert self.failedUpdateJsonLogFile.targetId == 42
        assert self.failedUpdateJsonLogFile.eventType == "jsonLogFileLifeCycleError"
        assert self.failedUpdateJsonLogFile.event == "failed update json log file"
        assert self.failedUpdateJsonLogFile.eventCode == 500
        assert self.failedUpdateJsonLogFile.classType == "FailedUpdateJsonLogFile"
        assert self.failedUpdateJsonLogFile.className == "FailedUpdateJsonLogFile"
        assert self.failedUpdateJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileLifeCycleError"
        assert defaultErr.event == "failed update json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonLogFile):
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
            FailedUpdateJsonLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonLogFile.to_dict()
        createdError = FailedUpdateJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonLogFile.to_json()
        createdError = FailedUpdateJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonLogFile.to_bytes()
        createdError = FailedUpdateJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonLogFile.set_target_from_file, self.failedUpdateJsonLogFile.set_target_from_instance):
            self.failedUpdateJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFile.targetId == 55
            assert self.failedUpdateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFile.targetClassName == "CustomFile"
            assert self.failedUpdateJsonLogFile.targetClassId == 12
            assert self.failedUpdateJsonLogFile.targetClassCode == 0x120
            assert self.failedUpdateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonLogFile.targetId == 55
            assert self.failedUpdateJsonLogFile.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonLogFile.lock()
        assert self.failedUpdateJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonLogFile.update({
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
        assert self.failedUpdateJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedUpdateJsonLogFile.targetFileName == "updated.log"
        assert self.failedUpdateJsonLogFile.targetFileSize == 88
        assert self.failedUpdateJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonLogFile.targetId == 43
        assert self.failedUpdateJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonLogFile(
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
            event="failed update file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFile_identity",
            description="instance of failed update json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json log file error_identity",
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
                FailedUpdateJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonLogFile.__init_from_json__(instance.to_json()),
                FailedUpdateJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonLogFile, FileEvent)
        assert isinstance(self.failedUpdateJsonLogFile, FileError)
        assert isinstance(self.failedUpdateJsonLogFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateJsonLogFile, FailedUpdateFile)
        assert isinstance(self.failedUpdateJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonLogFile, JsonFileError)
        assert isinstance(self.failedUpdateJsonLogFile, JsonFileLifeCycleError)
        assert isinstance(self.failedUpdateJsonLogFile, FailedUpdateJsonFile)
        assert isinstance(self.failedUpdateJsonLogFile, LogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFile, LogFileError)
        assert isinstance(self.failedUpdateJsonLogFile, LogFileLifeCycleError)
        assert isinstance(self.failedUpdateJsonLogFile, FailedUpdateLogFile)
        assert isinstance(self.failedUpdateJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFile, JsonLogFileLifeCycleError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonLogFile.set_target_from_file, self.failedUpdateJsonLogFile.set_target_from_instance):
            self.failedUpdateJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFile.targetJsonIsValid == True
            assert self.failedUpdateJsonLogFile.targetJsonRootType == "lines"
            assert self.failedUpdateJsonLogFile.targetJsonLength == 2

            checksum = self.failedUpdateJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFile, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFile, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFile, attrName)
            assert getattr(self.failedUpdateJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFile.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFile.to_dict() == {}
            assert str(self.failedUpdateJsonLogFile) == "class not conform"

            setattr(self.failedUpdateJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFile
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

        for setTarget in (self.failedUpdateJsonLogFile.set_target_from_file, self.failedUpdateJsonLogFile.set_target_from_instance):
            self.failedUpdateJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFile.targetLogIsValid == True
            assert self.failedUpdateJsonLogFile.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateJsonLogFile.targetLogIsValid == False
            assert self.failedUpdateJsonLogFile.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFile, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFile, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFile, attrName)
            assert getattr(self.failedUpdateJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFile.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFile.to_dict() == {}
            assert str(self.failedUpdateJsonLogFile) == "class not conform"

            setattr(self.failedUpdateJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateJsonLogFile.to_dict()
        checksum = self.failedUpdateJsonLogFile.checksum

        assert self.failedUpdateJsonLogFile.update("not_a_dict") == False
        assert self.failedUpdateJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFile.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFile, "to_dict", return_value=False):
            assert self.failedUpdateJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFile, "from_dict", return_value=False):
            assert self.failedUpdateJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonLogFile.check_attributes_conformity() == False

        self.failedUpdateJsonLogFile.lock()
        assert self.failedUpdateJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFile.from_dict(data) == False