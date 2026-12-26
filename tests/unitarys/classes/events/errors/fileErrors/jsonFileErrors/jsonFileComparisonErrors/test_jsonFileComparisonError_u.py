"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.jsonFileComparisonError import *

class Test_jsonFileComparisonError_u(unittest.TestCase):
    """
        testing class of the JsonFileComparisonError

            attribute:
                jsonFileComparisonError: class to test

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
        self.jsonFileComparisonError = JsonFileComparisonError(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileComparisonError",
            event="json file comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileComparisonError",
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
        assert isinstance(self.jsonFileComparisonError, JsonFileComparisonError)
        assert isinstance(self.jsonFileComparisonError, ClassComparisonError)
        assert isinstance(self.jsonFileComparisonError, ClassComparisonEvent)
        assert isinstance(self.jsonFileComparisonError, ClassError)
        assert isinstance(self.jsonFileComparisonError, JsonFileError)
        assert isinstance(self.jsonFileComparisonError, JsonFileEvent)
        assert isinstance(self.jsonFileComparisonError, ClassEvent)
        assert isinstance(self.jsonFileComparisonError, Error)
        assert isinstance(self.jsonFileComparisonError, Event)
        assert isinstance(self.jsonFileComparisonError, MainClass)
        assert isinstance(self.jsonFileComparisonError, Exception)

        assert self.jsonFileComparisonError.id == 1
        assert self.jsonFileComparisonError.comparedId == 99
        assert self.jsonFileComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.jsonFileComparisonError.targetId == 42
        assert self.jsonFileComparisonError.eventType == "jsonFileComparisonError"
        assert self.jsonFileComparisonError.event == "json file comparison error"
        assert self.jsonFileComparisonError.eventCode == 500
        assert self.jsonFileComparisonError.classType == "JsonFileComparisonError"
        assert self.jsonFileComparisonError.className == "JsonFileComparisonError"
        assert self.jsonFileComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileComparisonError"
        assert defaultErr.event == "json file comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileComparisonError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonFileComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileComparisonError.to_dict()
        createdError = JsonFileComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileComparisonError)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileComparisonError.to_json()
        createdError = JsonFileComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileComparisonError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileComparisonError.to_bytes()
        createdError = JsonFileComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileComparisonError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileComparisonError.set_target_from_file, self.jsonFileComparisonError.set_target_from_instance):
            self.jsonFileComparisonError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileComparisonError.targetId == 55
            assert self.jsonFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileComparisonError.targetClassName == "CustomFile"
            assert self.jsonFileComparisonError.targetClassId == 12
            assert self.jsonFileComparisonError.targetClassCode == 0x120
            assert self.jsonFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.jsonFileComparisonError.targetFileName == sourceFile.fileName
            assert self.jsonFileComparisonError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileComparisonError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileComparisonError.targetId == 55
            assert self.jsonFileComparisonError.targetFileSize == sourceFile.fileSize

        self.jsonFileComparisonError.lock()
        assert self.jsonFileComparisonError.set_target_from_file(sourceFile) == False
        assert self.jsonFileComparisonError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileComparisonError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileComparisonError.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileComparisonError.targetFilePath == "data/updated.json"
        assert self.jsonFileComparisonError.targetFileName == "updated.json"
        assert self.jsonFileComparisonError.targetFileSize == 88
        assert self.jsonFileComparisonError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileComparisonError.targetId == 43
        assert self.jsonFileComparisonError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileComparisonError, attrName, new=badValue):
                assert self.jsonFileComparisonError.check_attributes_conformity() == False
                assert self.jsonFileComparisonError.to_dict() == {}
                assert str(self.jsonFileComparisonError) == "class not conform"

        with patch.object(ClassComparisonError, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileComparisonError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileComparisonError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonFileComparisonError.to_dict()
        checksum = self.jsonFileComparisonError.checksum

        assert self.jsonFileComparisonError.update(False) == False
        assert self.jsonFileComparisonError.update({"unknownOnly": 123}) == False
        assert self.jsonFileComparisonError.from_dict(False) == False
        assert self.jsonFileComparisonError.from_dict({"bad": "dict"}) == False

        with patch.object(FileComparisonError, 'from_dict', return_value=False):
            assert self.jsonFileComparisonError.from_dict(data) == False

        with patch.object(FileComparisonError, 'to_dict', return_value=False):
            assert self.jsonFileComparisonError.to_dict() == {}

        assert self.jsonFileComparisonError.checksum == checksum

        self.jsonFileComparisonError.lock()
        checksum = self.jsonFileComparisonError.checksum
        assert self.jsonFileComparisonError.update({"targetFileSize": 999}) == False
        assert self.jsonFileComparisonError.from_dict(data) == False
        assert self.jsonFileComparisonError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileComparisonError(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileComparisonError_identity",
            description="instance of json file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file comparison error of the core_identity",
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
                JsonFileComparisonError.__init_from_dict__(instance.to_dict()),
                JsonFileComparisonError.__init_from_json__(instance.to_json()),
                JsonFileComparisonError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileComparisonError, FileEvent)
        assert isinstance(self.jsonFileComparisonError, FileError)
        assert isinstance(self.jsonFileComparisonError, FileComparisonError)
        assert isinstance(self.jsonFileComparisonError, JsonFileEvent)
        assert isinstance(self.jsonFileComparisonError, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileComparisonError.set_target_from_file, self.jsonFileComparisonError.set_target_from_instance):
            self.jsonFileComparisonError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.jsonFileComparisonError.targetJsonIsValid == True
            assert self.jsonFileComparisonError.targetJsonRootType == "object"
            assert self.jsonFileComparisonError.targetJsonLength == 2

            checksum = self.jsonFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileComparisonError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileComparisonError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileComparisonError, attrName, newValue)
            assert getattr(self.jsonFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileComparisonError, attrName, badValue)

            assert getattr(self.jsonFileComparisonError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileComparisonError, attrName)
            assert getattr(self.jsonFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileComparisonError.check_attributes_conformity() == False
            assert self.jsonFileComparisonError.to_dict() == {}
            assert str(self.jsonFileComparisonError) == "class not conform"

            setattr(self.jsonFileComparisonError, f"_{attrName}", goodValue)
            assert self.jsonFileComparisonError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileComparisonError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileComparisonError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileComparisonError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileComparisonError.to_dict()
        checksum = self.jsonFileComparisonError.checksum

        assert self.jsonFileComparisonError.update("not_a_dict") == False
        assert self.jsonFileComparisonError.update({"unknownKey": 1}) == False
        assert self.jsonFileComparisonError.from_dict("not_a_dict") == False
        assert self.jsonFileComparisonError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileComparisonError.checksum == checksum

        with mock.patch.object(FileComparisonError, "to_dict", return_value=False):
            assert self.jsonFileComparisonError.to_dict() == {}
        with mock.patch.object(FileComparisonError, "from_dict", return_value=False):
            assert self.jsonFileComparisonError.from_dict(data) == False
        with mock.patch.object(FileComparisonError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileComparisonError.check_attributes_conformity() == False

        self.jsonFileComparisonError.lock()
        assert self.jsonFileComparisonError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileComparisonError.from_dict(data) == False
