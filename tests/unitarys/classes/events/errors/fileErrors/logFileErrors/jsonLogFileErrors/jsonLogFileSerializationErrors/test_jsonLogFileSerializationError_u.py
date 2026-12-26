"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.jsonLogFileSerializationError import *

class Test_jsonLogFileSerializationError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileSerializationError

            attribute:
                jsonLogFileSerializationError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileSerializationError = JsonLogFileSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="jsonLogFileSerializationError",
            event="json log file serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileSerializationError, JsonLogFileSerializationError)
        assert isinstance(self.jsonLogFileSerializationError, ClassSerializationError)
        assert isinstance(self.jsonLogFileSerializationError, ClassSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationError, ClassError)
        assert isinstance(self.jsonLogFileSerializationError, JsonLogFileError)
        assert isinstance(self.jsonLogFileSerializationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSerializationError, ClassEvent)
        assert isinstance(self.jsonLogFileSerializationError, Error)
        assert isinstance(self.jsonLogFileSerializationError, Event)
        assert isinstance(self.jsonLogFileSerializationError, MainClass)
        assert isinstance(self.jsonLogFileSerializationError, Exception)

        assert self.jsonLogFileSerializationError.id == 1
        assert self.jsonLogFileSerializationError.serializationFormat == "json"
        assert self.jsonLogFileSerializationError.targetId == 42
        assert self.jsonLogFileSerializationError.eventType == "jsonLogFileSerializationError"
        assert self.jsonLogFileSerializationError.event == "json log file serialization error"
        assert self.jsonLogFileSerializationError.eventCode == 500
        assert self.jsonLogFileSerializationError.classType == "JsonLogFileSerializationError"
        assert self.jsonLogFileSerializationError.className == "JsonLogFileSerializationError"
        assert self.jsonLogFileSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileSerializationError"
        assert defaultErr.event == "json log file serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            JsonLogFileSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileSerializationError.to_dict()
        createdError = JsonLogFileSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileSerializationError.to_json()
        createdError = JsonLogFileSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileSerializationError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileSerializationError.to_bytes()
        createdError = JsonLogFileSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileSerializationError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileSerializationError.set_target_from_file, self.jsonLogFileSerializationError.set_target_from_instance):
            self.jsonLogFileSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationError.targetId == 55
            assert self.jsonLogFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationError.targetClassName == "CustomFile"
            assert self.jsonLogFileSerializationError.targetClassId == 12
            assert self.jsonLogFileSerializationError.targetClassCode == 0x120
            assert self.jsonLogFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileSerializationError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileSerializationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileSerializationError.targetId == 55
            assert self.jsonLogFileSerializationError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileSerializationError.lock()
        assert self.jsonLogFileSerializationError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileSerializationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileSerializationError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileSerializationError.update({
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
        assert self.jsonLogFileSerializationError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileSerializationError.targetFileName == "updated.log"
        assert self.jsonLogFileSerializationError.targetFileSize == 88
        assert self.jsonLogFileSerializationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileSerializationError.targetId == 43
        assert self.jsonLogFileSerializationError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileSerializationError, attrName, new=badValue):
                assert self.jsonLogFileSerializationError.check_attributes_conformity() == False
                assert self.jsonLogFileSerializationError.to_dict() == {}
                assert str(self.jsonLogFileSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileSerializationError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileSerializationError.to_dict()
        checksum = self.jsonLogFileSerializationError.checksum

        assert self.jsonLogFileSerializationError.update(False) == False
        assert self.jsonLogFileSerializationError.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileSerializationError.from_dict(False) == False
        assert self.jsonLogFileSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileSerializationError, 'from_dict', return_value=False):
            assert self.jsonLogFileSerializationError.from_dict(data) == False

        with patch.object(JsonFileSerializationError, 'to_dict', return_value=False):
            assert self.jsonLogFileSerializationError.to_dict() == {}

        assert self.jsonLogFileSerializationError.checksum == checksum

        self.jsonLogFileSerializationError.lock()
        checksum = self.jsonLogFileSerializationError.checksum
        assert self.jsonLogFileSerializationError.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileSerializationError.from_dict(data) == False
        assert self.jsonLogFileSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileSerializationError(
            serializationFormat="json_identity",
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
            eventType="fileSerializationError_identity",
            event="json log file serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileSerializationError_identity",
            description="instance of json log file serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json log file serialization error of the core_identity",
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
                JsonLogFileSerializationError.__init_from_dict__(instance.to_dict()),
                JsonLogFileSerializationError.__init_from_json__(instance.to_json()),
                JsonLogFileSerializationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileSerializationError, FileEvent)
        assert isinstance(self.jsonLogFileSerializationError, FileError)
        assert isinstance(self.jsonLogFileSerializationError, FileSerializationError)
        assert isinstance(self.jsonLogFileSerializationError, JsonFileEvent)
        assert isinstance(self.jsonLogFileSerializationError, JsonFileError)
        assert isinstance(self.jsonLogFileSerializationError, JsonFileSerializationError)
        assert isinstance(self.jsonLogFileSerializationError, LogFileEvent)
        assert isinstance(self.jsonLogFileSerializationError, LogFileError)
        assert isinstance(self.jsonLogFileSerializationError, LogFileSerializationError)
        assert isinstance(self.jsonLogFileSerializationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSerializationError, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileSerializationError.set_target_from_file, self.jsonLogFileSerializationError.set_target_from_instance):
            self.jsonLogFileSerializationError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationError.targetJsonIsValid == True
            assert self.jsonLogFileSerializationError.targetJsonRootType == "lines"
            assert self.jsonLogFileSerializationError.targetJsonLength == 2

            checksum = self.jsonLogFileSerializationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSerializationError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileSerializationError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileSerializationError, attrName, newValue)
            assert getattr(self.jsonLogFileSerializationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSerializationError, attrName, badValue)

            assert getattr(self.jsonLogFileSerializationError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSerializationError, attrName)
            assert getattr(self.jsonLogFileSerializationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSerializationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSerializationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == False
            assert self.jsonLogFileSerializationError.to_dict() == {}
            assert str(self.jsonLogFileSerializationError) == "class not conform"

            setattr(self.jsonLogFileSerializationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileSerializationError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileSerializationError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSerializationError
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

        for setTarget in (self.jsonLogFileSerializationError.set_target_from_file, self.jsonLogFileSerializationError.set_target_from_instance):
            self.jsonLogFileSerializationError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationError.targetLogIsValid == True
            assert self.jsonLogFileSerializationError.targetLogEntryCount == 2
            assert self.jsonLogFileSerializationError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileSerializationError.targetLogIsValid == False
            assert self.jsonLogFileSerializationError.targetLogEntryCount == 2
            assert self.jsonLogFileSerializationError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileSerializationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSerializationError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileSerializationError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileSerializationError, attrName, newValue)
            assert getattr(self.jsonLogFileSerializationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSerializationError, attrName, badValue)

            assert getattr(self.jsonLogFileSerializationError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSerializationError, attrName)
            assert getattr(self.jsonLogFileSerializationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSerializationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSerializationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == False
            assert self.jsonLogFileSerializationError.to_dict() == {}
            assert str(self.jsonLogFileSerializationError) == "class not conform"

            setattr(self.jsonLogFileSerializationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileSerializationError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileSerializationError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSerializationError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileSerializationError.to_dict()
        checksum = self.jsonLogFileSerializationError.checksum

        assert self.jsonLogFileSerializationError.update("not_a_dict") == False
        assert self.jsonLogFileSerializationError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileSerializationError.from_dict("not_a_dict") == False
        assert self.jsonLogFileSerializationError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSerializationError.checksum == checksum

        with mock.patch.object(JsonFileSerializationError, "to_dict", return_value=False):
            assert self.jsonLogFileSerializationError.to_dict() == {}
        with mock.patch.object(JsonFileSerializationError, "from_dict", return_value=False):
            assert self.jsonLogFileSerializationError.from_dict(data) == False
        with mock.patch.object(JsonFileSerializationError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileSerializationError.check_attributes_conformity() == False

        self.jsonLogFileSerializationError.lock()
        assert self.jsonLogFileSerializationError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSerializationError.from_dict(data) == False