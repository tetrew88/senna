"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.jsonLogFileManipulationError import *

class Test_jsonLogFileManipulationError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileManipulationError

            attribute:
                jsonLogFileManipulationError: class to test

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
        self.jsonLogFileManipulationError = JsonLogFileManipulationError(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="move",
            destinationPath="data/archive/report.log",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileManipulationError",
            event="json log file manipulation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileManipulationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileManipulationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileManipulationError)
        assert isinstance(self.jsonLogFileManipulationError, FileManipulationEvent)
        assert isinstance(self.jsonLogFileManipulationError, FileOperationError)
        assert isinstance(self.jsonLogFileManipulationError, FileOperationEvent)
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileError)
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileManipulationError, ClassError)
        assert isinstance(self.jsonLogFileManipulationError, ClassEvent)
        assert isinstance(self.jsonLogFileManipulationError, Error)
        assert isinstance(self.jsonLogFileManipulationError, Event)
        assert isinstance(self.jsonLogFileManipulationError, MainClass)
        assert isinstance(self.jsonLogFileManipulationError, Exception)

        assert self.jsonLogFileManipulationError.id == 1
        assert self.jsonLogFileManipulationError.targetFilePath == "data/report.log"
        assert self.jsonLogFileManipulationError.fileAction == "move"
        assert self.jsonLogFileManipulationError.destinationPath == "data/archive/report.log"
        assert self.jsonLogFileManipulationError.targetId == 42
        assert self.jsonLogFileManipulationError.eventType == "jsonLogFileManipulationError"
        assert self.jsonLogFileManipulationError.event == "json log file manipulation error"
        assert self.jsonLogFileManipulationError.eventCode == 500
        assert self.jsonLogFileManipulationError.classType == "JsonLogFileManipulationError"
        assert self.jsonLogFileManipulationError.className == "JsonLogFileManipulationError"
        assert self.jsonLogFileManipulationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileManipulationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileManipulationError"
        assert defaultErr.event == "json log file manipulation error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileManipulationError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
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
            JsonLogFileManipulationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileManipulationError.to_dict()
        createdError = JsonLogFileManipulationError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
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
        assert createdError.fileAction == "move"
        assert createdError.destinationPath == "data/archive/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileManipulationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileManipulationError.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileManipulationError.to_json()
        createdError = JsonLogFileManipulationError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileManipulationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileManipulationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileManipulationError.to_bytes()
        createdError = JsonLogFileManipulationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileManipulationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileManipulationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileManipulationError.set_target_from_file, self.jsonLogFileManipulationError.set_target_from_instance):
            self.jsonLogFileManipulationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileManipulationError.targetId == 55
            assert self.jsonLogFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileManipulationError.targetClassName == "CustomFile"
            assert self.jsonLogFileManipulationError.targetClassId == 12
            assert self.jsonLogFileManipulationError.targetClassCode == 0x120
            assert self.jsonLogFileManipulationError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileManipulationError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileManipulationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileManipulationError.lock()
        assert self.jsonLogFileManipulationError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileManipulationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileManipulationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileManipulationError.update({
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
        assert self.jsonLogFileManipulationError.targetFileSize == 88
        assert self.jsonLogFileManipulationError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileManipulationError.targetFileName == "updated.log"
        assert self.jsonLogFileManipulationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileManipulationError.targetId == 43
        assert self.jsonLogFileManipulationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileManipulationError(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="json log file manipulation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileManipulationError_identity",
            description="instance of json log file manipulation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file manipulation error_identity",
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
                JsonLogFileManipulationError.__init_from_dict__(instance.to_dict()),
                JsonLogFileManipulationError.__init_from_json__(instance.to_json()),
                JsonLogFileManipulationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileManipulationError, FileEvent)
        assert isinstance(self.jsonLogFileManipulationError, FileError)
        assert isinstance(self.jsonLogFileManipulationError, FileOperationEvent)
        assert isinstance(self.jsonLogFileManipulationError, FileOperationError)
        assert isinstance(self.jsonLogFileManipulationError, FileManipulationEvent)
        assert isinstance(self.jsonLogFileManipulationError, FileManipulationError)
        assert isinstance(self.jsonLogFileManipulationError, JsonFileEvent)
        assert isinstance(self.jsonLogFileManipulationError, JsonFileError)
        assert isinstance(self.jsonLogFileManipulationError, JsonFileOperationError)
        assert isinstance(self.jsonLogFileManipulationError, JsonFileManipulationError)
        assert isinstance(self.jsonLogFileManipulationError, LogFileEvent)
        assert isinstance(self.jsonLogFileManipulationError, LogFileError)
        assert isinstance(self.jsonLogFileManipulationError, LogFileOperationError)
        assert isinstance(self.jsonLogFileManipulationError, LogFileManipulationError)
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileError)
        assert isinstance(self.jsonLogFileManipulationError, JsonLogFileOperationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileManipulationError.set_target_from_file, self.jsonLogFileManipulationError.set_target_from_instance):
            self.jsonLogFileManipulationError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileManipulationError.targetJsonIsValid == True
            assert self.jsonLogFileManipulationError.targetJsonRootType == "lines"
            assert self.jsonLogFileManipulationError.targetJsonLength == 2

            checksum = self.jsonLogFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileManipulationError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileManipulationError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileManipulationError, attrName, newValue)
            assert getattr(self.jsonLogFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileManipulationError, attrName, badValue)

            assert getattr(self.jsonLogFileManipulationError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileManipulationError, attrName)
            assert getattr(self.jsonLogFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileManipulationError.check_attributes_conformity() == False
            assert self.jsonLogFileManipulationError.to_dict() == {}
            assert str(self.jsonLogFileManipulationError) == "class not conform"

            setattr(self.jsonLogFileManipulationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileManipulationError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileManipulationError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileManipulationError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileManipulationError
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

        for setTarget in (self.jsonLogFileManipulationError.set_target_from_file, self.jsonLogFileManipulationError.set_target_from_instance):
            self.jsonLogFileManipulationError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileManipulationError.targetLogIsValid == True
            assert self.jsonLogFileManipulationError.targetLogEntryCount == 2
            assert self.jsonLogFileManipulationError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileManipulationError.targetLogIsValid == False
            assert self.jsonLogFileManipulationError.targetLogEntryCount == 2
            assert self.jsonLogFileManipulationError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileManipulationError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileManipulationError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileManipulationError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileManipulationError, attrName, newValue)
            assert getattr(self.jsonLogFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileManipulationError, attrName, badValue)

            assert getattr(self.jsonLogFileManipulationError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileManipulationError, attrName)
            assert getattr(self.jsonLogFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileManipulationError.check_attributes_conformity() == False
            assert self.jsonLogFileManipulationError.to_dict() == {}
            assert str(self.jsonLogFileManipulationError) == "class not conform"

            setattr(self.jsonLogFileManipulationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileManipulationError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileManipulationError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileManipulationError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileManipulationError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileManipulationError.to_dict()
        checksum = self.jsonLogFileManipulationError.checksum

        assert self.jsonLogFileManipulationError.update("not_a_dict") == False
        assert self.jsonLogFileManipulationError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileManipulationError.from_dict("not_a_dict") == False
        assert self.jsonLogFileManipulationError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileManipulationError.checksum == checksum

        with mock.patch.object(JsonFileManipulationError, "to_dict", return_value=False):
            assert self.jsonLogFileManipulationError.to_dict() == {}
        with mock.patch.object(JsonFileManipulationError, "from_dict", return_value=False):
            assert self.jsonLogFileManipulationError.from_dict(data) == False
        with mock.patch.object(JsonFileManipulationError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileManipulationError.check_attributes_conformity() == False

        self.jsonLogFileManipulationError.lock()
        assert self.jsonLogFileManipulationError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileManipulationError.from_dict(data) == False