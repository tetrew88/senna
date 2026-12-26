"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.jsonLogFileMetadataError import *

class Test_jsonLogFileMetadataError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileMetadataError

            attribute:
                jsonLogFileMetadataError: class to test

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
        self.jsonLogFileMetadataError = JsonLogFileMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="jsonLogFileMetadataError",
            event="json log file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileMetadataError, JsonLogFileMetadataError)
        assert isinstance(self.jsonLogFileMetadataError, ClassMetadataError)
        assert isinstance(self.jsonLogFileMetadataError, ClassMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataError, ClassError)
        assert isinstance(self.jsonLogFileMetadataError, JsonLogFileError)
        assert isinstance(self.jsonLogFileMetadataError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileMetadataError, ClassEvent)
        assert isinstance(self.jsonLogFileMetadataError, Error)
        assert isinstance(self.jsonLogFileMetadataError, Event)
        assert isinstance(self.jsonLogFileMetadataError, MainClass)
        assert isinstance(self.jsonLogFileMetadataError, Exception)

        assert self.jsonLogFileMetadataError.id == 1
        assert self.jsonLogFileMetadataError.metadataField == "description"
        assert self.jsonLogFileMetadataError.modifiedKeys == ["description"]
        assert self.jsonLogFileMetadataError.targetId == 42
        assert self.jsonLogFileMetadataError.eventType == "jsonLogFileMetadataError"
        assert self.jsonLogFileMetadataError.event == "json log file metadata error"
        assert self.jsonLogFileMetadataError.eventCode == 500
        assert self.jsonLogFileMetadataError.classType == "JsonLogFileMetadataError"
        assert self.jsonLogFileMetadataError.className == "JsonLogFileMetadataError"
        assert self.jsonLogFileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileMetadataError"
        assert defaultErr.event == "json log file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            JsonLogFileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileMetadataError.to_dict()
        createdError = JsonLogFileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileMetadataError.to_json()
        createdError = JsonLogFileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileMetadataError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileMetadataError.to_bytes()
        createdError = JsonLogFileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileMetadataError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileMetadataError.set_target_from_file, self.jsonLogFileMetadataError.set_target_from_instance):
            self.jsonLogFileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataError.targetId == 55
            assert self.jsonLogFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataError.targetClassName == "CustomFile"
            assert self.jsonLogFileMetadataError.targetClassId == 12
            assert self.jsonLogFileMetadataError.targetClassCode == 0x120
            assert self.jsonLogFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileMetadataError.targetId == 55
            assert self.jsonLogFileMetadataError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileMetadataError.lock()
        assert self.jsonLogFileMetadataError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileMetadataError.update({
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
        assert self.jsonLogFileMetadataError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileMetadataError.targetFileName == "updated.log"
        assert self.jsonLogFileMetadataError.targetFileSize == 88
        assert self.jsonLogFileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileMetadataError.targetId == 43
        assert self.jsonLogFileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileMetadataError, attrName, new=badValue):
                assert self.jsonLogFileMetadataError.check_attributes_conformity() == False
                assert self.jsonLogFileMetadataError.to_dict() == {}
                assert str(self.jsonLogFileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileMetadataError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileMetadataError.to_dict()
        checksum = self.jsonLogFileMetadataError.checksum

        assert self.jsonLogFileMetadataError.update(False) == False
        assert self.jsonLogFileMetadataError.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileMetadataError.from_dict(False) == False
        assert self.jsonLogFileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileMetadataError, 'from_dict', return_value=False):
            assert self.jsonLogFileMetadataError.from_dict(data) == False

        with patch.object(JsonFileMetadataError, 'to_dict', return_value=False):
            assert self.jsonLogFileMetadataError.to_dict() == {}

        assert self.jsonLogFileMetadataError.checksum == checksum

        self.jsonLogFileMetadataError.lock()
        checksum = self.jsonLogFileMetadataError.checksum
        assert self.jsonLogFileMetadataError.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileMetadataError.from_dict(data) == False
        assert self.jsonLogFileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="json log file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of json log file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json log file metadata error of the core_identity",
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
                JsonLogFileMetadataError.__init_from_dict__(instance.to_dict()),
                JsonLogFileMetadataError.__init_from_json__(instance.to_json()),
                JsonLogFileMetadataError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileMetadataError, FileEvent)
        assert isinstance(self.jsonLogFileMetadataError, FileError)
        assert isinstance(self.jsonLogFileMetadataError, FileMetadataError)
        assert isinstance(self.jsonLogFileMetadataError, JsonFileEvent)
        assert isinstance(self.jsonLogFileMetadataError, JsonFileError)
        assert isinstance(self.jsonLogFileMetadataError, JsonFileMetadataError)
        assert isinstance(self.jsonLogFileMetadataError, LogFileEvent)
        assert isinstance(self.jsonLogFileMetadataError, LogFileError)
        assert isinstance(self.jsonLogFileMetadataError, LogFileMetadataError)
        assert isinstance(self.jsonLogFileMetadataError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileMetadataError, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileMetadataError.set_target_from_file, self.jsonLogFileMetadataError.set_target_from_instance):
            self.jsonLogFileMetadataError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataError.targetJsonIsValid == True
            assert self.jsonLogFileMetadataError.targetJsonRootType == "lines"
            assert self.jsonLogFileMetadataError.targetJsonLength == 2

            checksum = self.jsonLogFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileMetadataError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileMetadataError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileMetadataError, attrName, newValue)
            assert getattr(self.jsonLogFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileMetadataError, attrName, badValue)

            assert getattr(self.jsonLogFileMetadataError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileMetadataError, attrName)
            assert getattr(self.jsonLogFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == False
            assert self.jsonLogFileMetadataError.to_dict() == {}
            assert str(self.jsonLogFileMetadataError) == "class not conform"

            setattr(self.jsonLogFileMetadataError, f"_{attrName}", goodValue)
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileMetadataError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileMetadataError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileMetadataError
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

        for setTarget in (self.jsonLogFileMetadataError.set_target_from_file, self.jsonLogFileMetadataError.set_target_from_instance):
            self.jsonLogFileMetadataError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataError.targetLogIsValid == True
            assert self.jsonLogFileMetadataError.targetLogEntryCount == 2
            assert self.jsonLogFileMetadataError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileMetadataError.targetLogIsValid == False
            assert self.jsonLogFileMetadataError.targetLogEntryCount == 2
            assert self.jsonLogFileMetadataError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileMetadataError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileMetadataError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileMetadataError, attrName, newValue)
            assert getattr(self.jsonLogFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileMetadataError, attrName, badValue)

            assert getattr(self.jsonLogFileMetadataError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileMetadataError, attrName)
            assert getattr(self.jsonLogFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == False
            assert self.jsonLogFileMetadataError.to_dict() == {}
            assert str(self.jsonLogFileMetadataError) == "class not conform"

            setattr(self.jsonLogFileMetadataError, f"_{attrName}", goodValue)
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileMetadataError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileMetadataError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileMetadataError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileMetadataError.to_dict()
        checksum = self.jsonLogFileMetadataError.checksum

        assert self.jsonLogFileMetadataError.update("not_a_dict") == False
        assert self.jsonLogFileMetadataError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileMetadataError.from_dict("not_a_dict") == False
        assert self.jsonLogFileMetadataError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileMetadataError.checksum == checksum

        with mock.patch.object(JsonFileMetadataError, "to_dict", return_value=False):
            assert self.jsonLogFileMetadataError.to_dict() == {}
        with mock.patch.object(JsonFileMetadataError, "from_dict", return_value=False):
            assert self.jsonLogFileMetadataError.from_dict(data) == False
        with mock.patch.object(JsonFileMetadataError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileMetadataError.check_attributes_conformity() == False

        self.jsonLogFileMetadataError.lock()
        assert self.jsonLogFileMetadataError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileMetadataError.from_dict(data) == False