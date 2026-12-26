"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.jsonLogFileComparisonError import *

class Test_jsonLogFileComparisonError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileComparisonError

            attribute:
                jsonLogFileComparisonError: class to test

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
        self.jsonLogFileComparisonError = JsonLogFileComparisonError(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="jsonLogFileComparisonError",
            event="json log file comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileComparisonError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileComparisonErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileComparisonError, JsonLogFileComparisonError)
        assert isinstance(self.jsonLogFileComparisonError, ClassComparisonError)
        assert isinstance(self.jsonLogFileComparisonError, ClassComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonError, ClassError)
        assert isinstance(self.jsonLogFileComparisonError, JsonLogFileError)
        assert isinstance(self.jsonLogFileComparisonError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileComparisonError, ClassEvent)
        assert isinstance(self.jsonLogFileComparisonError, Error)
        assert isinstance(self.jsonLogFileComparisonError, Event)
        assert isinstance(self.jsonLogFileComparisonError, MainClass)
        assert isinstance(self.jsonLogFileComparisonError, Exception)

        assert self.jsonLogFileComparisonError.id == 1
        assert self.jsonLogFileComparisonError.comparedId == 99
        assert self.jsonLogFileComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.jsonLogFileComparisonError.targetId == 42
        assert self.jsonLogFileComparisonError.eventType == "jsonLogFileComparisonError"
        assert self.jsonLogFileComparisonError.event == "json log file comparison error"
        assert self.jsonLogFileComparisonError.eventCode == 500
        assert self.jsonLogFileComparisonError.classType == "JsonLogFileComparisonError"
        assert self.jsonLogFileComparisonError.className == "JsonLogFileComparisonError"
        assert self.jsonLogFileComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileComparisonError"
        assert defaultErr.event == "json log file comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileComparisonError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            JsonLogFileComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileComparisonError.to_dict()
        createdError = JsonLogFileComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileComparisonError)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileComparisonError.to_json()
        createdError = JsonLogFileComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileComparisonError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileComparisonError.to_bytes()
        createdError = JsonLogFileComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileComparisonError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileComparisonError.set_target_from_file, self.jsonLogFileComparisonError.set_target_from_instance):
            self.jsonLogFileComparisonError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonError.targetId == 55
            assert self.jsonLogFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonError.targetClassName == "CustomFile"
            assert self.jsonLogFileComparisonError.targetClassId == 12
            assert self.jsonLogFileComparisonError.targetClassCode == 0x120
            assert self.jsonLogFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileComparisonError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileComparisonError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileComparisonError.targetId == 55
            assert self.jsonLogFileComparisonError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileComparisonError.lock()
        assert self.jsonLogFileComparisonError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileComparisonError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileComparisonError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileComparisonError.update({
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
        assert self.jsonLogFileComparisonError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileComparisonError.targetFileName == "updated.log"
        assert self.jsonLogFileComparisonError.targetFileSize == 88
        assert self.jsonLogFileComparisonError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileComparisonError.targetId == 43
        assert self.jsonLogFileComparisonError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileComparisonError, attrName, new=badValue):
                assert self.jsonLogFileComparisonError.check_attributes_conformity() == False
                assert self.jsonLogFileComparisonError.to_dict() == {}
                assert str(self.jsonLogFileComparisonError) == "class not conform"

        with patch.object(ClassComparisonError, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileComparisonError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileComparisonError.to_dict()
        checksum = self.jsonLogFileComparisonError.checksum

        assert self.jsonLogFileComparisonError.update(False) == False
        assert self.jsonLogFileComparisonError.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileComparisonError.from_dict(False) == False
        assert self.jsonLogFileComparisonError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileComparisonError, 'from_dict', return_value=False):
            assert self.jsonLogFileComparisonError.from_dict(data) == False

        with patch.object(JsonFileComparisonError, 'to_dict', return_value=False):
            assert self.jsonLogFileComparisonError.to_dict() == {}

        assert self.jsonLogFileComparisonError.checksum == checksum

        self.jsonLogFileComparisonError.lock()
        checksum = self.jsonLogFileComparisonError.checksum
        assert self.jsonLogFileComparisonError.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileComparisonError.from_dict(data) == False
        assert self.jsonLogFileComparisonError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileComparisonError(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="json log file comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileComparisonError_identity",
            description="instance of json log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json log file comparison error of the core_identity",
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
                JsonLogFileComparisonError.__init_from_dict__(instance.to_dict()),
                JsonLogFileComparisonError.__init_from_json__(instance.to_json()),
                JsonLogFileComparisonError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileComparisonError, FileEvent)
        assert isinstance(self.jsonLogFileComparisonError, FileError)
        assert isinstance(self.jsonLogFileComparisonError, FileComparisonError)
        assert isinstance(self.jsonLogFileComparisonError, JsonFileEvent)
        assert isinstance(self.jsonLogFileComparisonError, JsonFileError)
        assert isinstance(self.jsonLogFileComparisonError, JsonFileComparisonError)
        assert isinstance(self.jsonLogFileComparisonError, LogFileEvent)
        assert isinstance(self.jsonLogFileComparisonError, LogFileError)
        assert isinstance(self.jsonLogFileComparisonError, LogFileComparisonError)
        assert isinstance(self.jsonLogFileComparisonError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileComparisonError, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileComparisonError.set_target_from_file, self.jsonLogFileComparisonError.set_target_from_instance):
            self.jsonLogFileComparisonError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonError.targetJsonIsValid == True
            assert self.jsonLogFileComparisonError.targetJsonRootType == "lines"
            assert self.jsonLogFileComparisonError.targetJsonLength == 2

            checksum = self.jsonLogFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileComparisonError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileComparisonError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileComparisonError, attrName, newValue)
            assert getattr(self.jsonLogFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileComparisonError, attrName, badValue)

            assert getattr(self.jsonLogFileComparisonError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileComparisonError, attrName)
            assert getattr(self.jsonLogFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == False
            assert self.jsonLogFileComparisonError.to_dict() == {}
            assert str(self.jsonLogFileComparisonError) == "class not conform"

            setattr(self.jsonLogFileComparisonError, f"_{attrName}", goodValue)
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileComparisonError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileComparisonError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileComparisonError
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

        for setTarget in (self.jsonLogFileComparisonError.set_target_from_file, self.jsonLogFileComparisonError.set_target_from_instance):
            self.jsonLogFileComparisonError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonError.targetLogIsValid == True
            assert self.jsonLogFileComparisonError.targetLogEntryCount == 2
            assert self.jsonLogFileComparisonError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileComparisonError.targetLogIsValid == False
            assert self.jsonLogFileComparisonError.targetLogEntryCount == 2
            assert self.jsonLogFileComparisonError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileComparisonError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileComparisonError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileComparisonError, attrName, newValue)
            assert getattr(self.jsonLogFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileComparisonError, attrName, badValue)

            assert getattr(self.jsonLogFileComparisonError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileComparisonError, attrName)
            assert getattr(self.jsonLogFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == False
            assert self.jsonLogFileComparisonError.to_dict() == {}
            assert str(self.jsonLogFileComparisonError) == "class not conform"

            setattr(self.jsonLogFileComparisonError, f"_{attrName}", goodValue)
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileComparisonError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileComparisonError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileComparisonError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileComparisonError.to_dict()
        checksum = self.jsonLogFileComparisonError.checksum

        assert self.jsonLogFileComparisonError.update("not_a_dict") == False
        assert self.jsonLogFileComparisonError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileComparisonError.from_dict("not_a_dict") == False
        assert self.jsonLogFileComparisonError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileComparisonError.checksum == checksum

        with mock.patch.object(JsonFileComparisonError, "to_dict", return_value=False):
            assert self.jsonLogFileComparisonError.to_dict() == {}
        with mock.patch.object(JsonFileComparisonError, "from_dict", return_value=False):
            assert self.jsonLogFileComparisonError.from_dict(data) == False
        with mock.patch.object(JsonFileComparisonError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileComparisonError.check_attributes_conformity() == False

        self.jsonLogFileComparisonError.lock()
        assert self.jsonLogFileComparisonError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileComparisonError.from_dict(data) == False