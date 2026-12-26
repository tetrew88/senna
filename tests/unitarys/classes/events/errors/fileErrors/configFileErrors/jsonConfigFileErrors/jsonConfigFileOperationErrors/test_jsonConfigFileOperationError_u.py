"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileOperationError import *

class Test_jsonConfigFileOperationError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileOperationError

            attribute:
                jsonConfigFileOperationError: class to test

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
        self.jsonConfigFileOperationError = JsonConfigFileOperationError(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileOperationError",
            event="json config file operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileOperationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileOperationError, JsonConfigFileOperationError)
        assert isinstance(self.jsonConfigFileOperationError, FileOperationEvent)
        assert isinstance(self.jsonConfigFileOperationError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileOperationError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileOperationError, ClassError)
        assert isinstance(self.jsonConfigFileOperationError, ClassEvent)
        assert isinstance(self.jsonConfigFileOperationError, Error)
        assert isinstance(self.jsonConfigFileOperationError, Event)
        assert isinstance(self.jsonConfigFileOperationError, MainClass)
        assert isinstance(self.jsonConfigFileOperationError, Exception)

        assert self.jsonConfigFileOperationError.id == 1
        assert self.jsonConfigFileOperationError.targetFilePath == "data/report.json"
        assert self.jsonConfigFileOperationError.fileAction == "read"
        assert self.jsonConfigFileOperationError.targetId == 42
        assert self.jsonConfigFileOperationError.eventType == "jsonConfigFileOperationError"
        assert self.jsonConfigFileOperationError.event == "json config file operation error"
        assert self.jsonConfigFileOperationError.eventCode == 500
        assert self.jsonConfigFileOperationError.classType == "JsonConfigFileOperationError"
        assert self.jsonConfigFileOperationError.className == "JsonConfigFileOperationError"
        assert self.jsonConfigFileOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileOperationError"
        assert defaultErr.event == "json config file operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "JsonConfigFileOperationError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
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
            JsonConfigFileOperationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileOperationError.to_dict()
        createdError = JsonConfigFileOperationError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "jsonConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileOperationError.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileOperationError.to_json()
        createdError = JsonConfigFileOperationError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileOperationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileOperationError.to_bytes()
        createdError = JsonConfigFileOperationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileOperationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileOperationError.set_target_from_file, self.jsonConfigFileOperationError.set_target_from_instance):
            self.jsonConfigFileOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileOperationError.targetId == 55
            assert self.jsonConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileOperationError.targetClassName == "CustomFile"
            assert self.jsonConfigFileOperationError.targetClassId == 12
            assert self.jsonConfigFileOperationError.targetClassCode == 0x120
            assert self.jsonConfigFileOperationError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileOperationError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileOperationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileOperationError.lock()
        assert self.jsonConfigFileOperationError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileOperationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileOperationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileOperationError.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileOperationError.targetFileSize == 88
        assert self.jsonConfigFileOperationError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileOperationError.targetFileName == "updated.json"
        assert self.jsonConfigFileOperationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileOperationError.targetId == 43
        assert self.jsonConfigFileOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileOperationError(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="json config file operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileOperationError_identity",
            description="instance of json config file operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file operation error_identity",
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
                JsonConfigFileOperationError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileOperationError.__init_from_json__(instance.to_json()),
                JsonConfigFileOperationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileOperationError, FileEvent)
        assert isinstance(self.jsonConfigFileOperationError, FileError)
        assert isinstance(self.jsonConfigFileOperationError, FileOperationEvent)
        assert isinstance(self.jsonConfigFileOperationError, FileOperationError)
        assert isinstance(self.jsonConfigFileOperationError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileOperationError, JsonFileError)
        assert isinstance(self.jsonConfigFileOperationError, JsonFileOperationError)
        assert isinstance(self.jsonConfigFileOperationError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileOperationError, ConfigFileError)
        assert isinstance(self.jsonConfigFileOperationError, ConfigFileOperationError)
        assert isinstance(self.jsonConfigFileOperationError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileOperationError, JsonConfigFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileOperationError.set_target_from_file, self.jsonConfigFileOperationError.set_target_from_instance):
            self.jsonConfigFileOperationError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileOperationError.targetJsonIsValid == True
            assert self.jsonConfigFileOperationError.targetJsonRootType == "object"
            assert self.jsonConfigFileOperationError.targetJsonLength == 2

            checksum = self.jsonConfigFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileOperationError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileOperationError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileOperationError, attrName, newValue)
            assert getattr(self.jsonConfigFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileOperationError, attrName, badValue)

            assert getattr(self.jsonConfigFileOperationError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileOperationError, attrName)
            assert getattr(self.jsonConfigFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileOperationError.check_attributes_conformity() == False
            assert self.jsonConfigFileOperationError.to_dict() == {}
            assert str(self.jsonConfigFileOperationError) == "class not conform"

            setattr(self.jsonConfigFileOperationError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileOperationError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileOperationError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileOperationError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileOperationError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileOperationError.set_target_from_file, self.jsonConfigFileOperationError.set_target_from_instance):
            self.jsonConfigFileOperationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileOperationError.targetConfigIsValid == True
            assert self.jsonConfigFileOperationError.targetConfigFormat == "json"
            assert self.jsonConfigFileOperationError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileOperationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileOperationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileOperationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileOperationError, attrName, newValue)
            assert getattr(self.jsonConfigFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileOperationError, attrName, badValue)

            assert getattr(self.jsonConfigFileOperationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileOperationError, attrName)
            assert getattr(self.jsonConfigFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileOperationError.check_attributes_conformity() == False
            assert self.jsonConfigFileOperationError.to_dict() == {}
            assert str(self.jsonConfigFileOperationError) == "class not conform"

            setattr(self.jsonConfigFileOperationError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileOperationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileOperationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileOperationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileOperationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileOperationError.to_dict()
        checksum = self.jsonConfigFileOperationError.checksum

        assert self.jsonConfigFileOperationError.update("not_a_dict") == False
        assert self.jsonConfigFileOperationError.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileOperationError.from_dict("not_a_dict") == False
        assert self.jsonConfigFileOperationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileOperationError.checksum == checksum

        with mock.patch.object(JsonFileOperationError, "to_dict", return_value=False):
            assert self.jsonConfigFileOperationError.to_dict() == {}
        with mock.patch.object(JsonFileOperationError, "from_dict", return_value=False):
            assert self.jsonConfigFileOperationError.from_dict(data) == False
        with mock.patch.object(JsonFileOperationError, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileOperationError.check_attributes_conformity() == False

        self.jsonConfigFileOperationError.lock()
        assert self.jsonConfigFileOperationError.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileOperationError.from_dict(data) == False