"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileAlreadyExists import *

class Test_jsonFileAlreadyExists_u(unittest.TestCase):
    """
        testing class of the JsonFileAlreadyExists

            attribute:
                jsonFileAlreadyExists: class to test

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
        self.jsonFileAlreadyExists = JsonFileAlreadyExists(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileOperationError",
            event="json file already exists",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileAlreadyExists",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileAlreadyExists",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAlreadyExistsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileAlreadyExists, JsonFileAlreadyExists)
        assert isinstance(self.jsonFileAlreadyExists, FileOperationError)
        assert isinstance(self.jsonFileAlreadyExists, FileOperationEvent)
        assert isinstance(self.jsonFileAlreadyExists, JsonFileError)
        assert isinstance(self.jsonFileAlreadyExists, JsonFileEvent)
        assert isinstance(self.jsonFileAlreadyExists, ClassError)
        assert isinstance(self.jsonFileAlreadyExists, ClassEvent)
        assert isinstance(self.jsonFileAlreadyExists, Error)
        assert isinstance(self.jsonFileAlreadyExists, Event)
        assert isinstance(self.jsonFileAlreadyExists, MainClass)
        assert isinstance(self.jsonFileAlreadyExists, Exception)

        assert self.jsonFileAlreadyExists.id == 1
        assert self.jsonFileAlreadyExists.targetFilePath == "data/report.json"
        assert self.jsonFileAlreadyExists.fileAction == "read"
        assert self.jsonFileAlreadyExists.targetId == 42
        assert self.jsonFileAlreadyExists.eventType == "jsonFileOperationError"
        assert self.jsonFileAlreadyExists.event == "json file already exists"
        assert self.jsonFileAlreadyExists.eventCode == 409
        assert self.jsonFileAlreadyExists.classType == "JsonFileAlreadyExists"
        assert self.jsonFileAlreadyExists.className == "JsonFileAlreadyExists"
        assert self.jsonFileAlreadyExists.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileAlreadyExists(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileOperationError"
        assert defaultErr.event == "json file already exists"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileAlreadyExists"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileAlreadyExists):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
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
            JsonFileAlreadyExists(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileAlreadyExists(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileAlreadyExists(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileAlreadyExists.to_dict()
        createdError = JsonFileAlreadyExists.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "jsonFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAlreadyExists.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileAlreadyExists.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileAlreadyExists.to_json()
        createdError = JsonFileAlreadyExists.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAlreadyExists.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileAlreadyExists.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileAlreadyExists.to_bytes()
        createdError = JsonFileAlreadyExists.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAlreadyExists.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileAlreadyExists.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileAlreadyExists.set_target_from_file, self.jsonFileAlreadyExists.set_target_from_instance):
            self.jsonFileAlreadyExists.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAlreadyExists.targetId == 55
            assert self.jsonFileAlreadyExists.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAlreadyExists.targetClassName == "CustomFile"
            assert self.jsonFileAlreadyExists.targetClassId == 12
            assert self.jsonFileAlreadyExists.targetClassCode == 0x120
            assert self.jsonFileAlreadyExists.targetFileSize == sourceFile.fileSize
            assert self.jsonFileAlreadyExists.targetFilePath == sourceFile.filePath
            assert self.jsonFileAlreadyExists.targetFileName == sourceFile.fileName
            assert self.jsonFileAlreadyExists.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileAlreadyExists.lock()
        assert self.jsonFileAlreadyExists.set_target_from_file(sourceFile) == False
        assert self.jsonFileAlreadyExists.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileAlreadyExists.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileAlreadyExists(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileAlreadyExists.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileAlreadyExists.targetFileSize == 88
        assert self.jsonFileAlreadyExists.targetFilePath == "data/updated.json"
        assert self.jsonFileAlreadyExists.targetFileName == "updated.json"
        assert self.jsonFileAlreadyExists.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileAlreadyExists.targetId == 43
        assert self.jsonFileAlreadyExists.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileAlreadyExists(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileOperationError_identity",
            event="json file already exists_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAlreadyExists_identity",
            description="instance of json file already exists error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAlreadyExists_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file already exists error_identity",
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
                JsonFileAlreadyExists.__init_from_dict__(instance.to_dict()),
                JsonFileAlreadyExists.__init_from_json__(instance.to_json()),
                JsonFileAlreadyExists.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileAlreadyExists, FileEvent)
        assert isinstance(self.jsonFileAlreadyExists, FileError)
        assert isinstance(self.jsonFileAlreadyExists, FileOperationEvent)
        assert isinstance(self.jsonFileAlreadyExists, FileOperationError)
        assert isinstance(self.jsonFileAlreadyExists, FileAlreadyExists)
        assert isinstance(self.jsonFileAlreadyExists, JsonFileEvent)
        assert isinstance(self.jsonFileAlreadyExists, JsonFileError)
        assert isinstance(self.jsonFileAlreadyExists, JsonFileOperationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileAlreadyExists.set_target_from_file, self.jsonFileAlreadyExists.set_target_from_instance):
            self.jsonFileAlreadyExists.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAlreadyExists.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAlreadyExists.targetFilePath == sourceFile.filePath
            assert self.jsonFileAlreadyExists.targetJsonIsValid == True
            assert self.jsonFileAlreadyExists.targetJsonRootType == "object"
            assert self.jsonFileAlreadyExists.targetJsonLength == 2

            checksum = self.jsonFileAlreadyExists.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileAlreadyExists.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileAlreadyExists()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileAlreadyExists(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileAlreadyExists(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileAlreadyExists(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileAlreadyExists, attrName, newValue)
            assert getattr(self.jsonFileAlreadyExists, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileAlreadyExists, attrName, badValue)

            assert getattr(self.jsonFileAlreadyExists, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileAlreadyExists, attrName)
            assert getattr(self.jsonFileAlreadyExists, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileAlreadyExists, f"_{attrName}", badValue)
            assert getattr(self.jsonFileAlreadyExists, f"check_{attrName}_conformity")() == False
            assert self.jsonFileAlreadyExists.check_attributes_conformity() == False
            assert self.jsonFileAlreadyExists.to_dict() == {}
            assert str(self.jsonFileAlreadyExists) == "class not conform"

            setattr(self.jsonFileAlreadyExists, f"_{attrName}", goodValue)
            assert self.jsonFileAlreadyExists.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileAlreadyExists.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileAlreadyExists.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileAlreadyExists(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileAlreadyExists
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileAlreadyExists.to_dict()
        checksum = self.jsonFileAlreadyExists.checksum

        assert self.jsonFileAlreadyExists.update("not_a_dict") == False
        assert self.jsonFileAlreadyExists.update({"unknownKey": 1}) == False
        assert self.jsonFileAlreadyExists.from_dict("not_a_dict") == False
        assert self.jsonFileAlreadyExists.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileAlreadyExists.checksum == checksum

        with mock.patch.object(FileAlreadyExists, "to_dict", return_value=False):
            assert self.jsonFileAlreadyExists.to_dict() == {}
        with mock.patch.object(FileAlreadyExists, "from_dict", return_value=False):
            assert self.jsonFileAlreadyExists.from_dict(data) == False
        with mock.patch.object(FileAlreadyExists, "check_attributes_conformity", return_value=False):
            assert self.jsonFileAlreadyExists.check_attributes_conformity() == False

        self.jsonFileAlreadyExists.lock()
        assert self.jsonFileAlreadyExists.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileAlreadyExists.from_dict(data) == False
