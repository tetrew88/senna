"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.jsonConfigFileSerializationError import *

class Test_jsonConfigFileSerializationError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileSerializationError

            attribute:
                jsonConfigFileSerializationError: class to test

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
        self.jsonConfigFileSerializationError = JsonConfigFileSerializationError(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileSerializationError",
            event="json config file serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileSerializationError",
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
        assert isinstance(self.jsonConfigFileSerializationError, JsonConfigFileSerializationError)
        assert isinstance(self.jsonConfigFileSerializationError, ClassSerializationError)
        assert isinstance(self.jsonConfigFileSerializationError, ClassSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationError, ClassError)
        assert isinstance(self.jsonConfigFileSerializationError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileSerializationError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileSerializationError, ClassEvent)
        assert isinstance(self.jsonConfigFileSerializationError, Error)
        assert isinstance(self.jsonConfigFileSerializationError, Event)
        assert isinstance(self.jsonConfigFileSerializationError, MainClass)
        assert isinstance(self.jsonConfigFileSerializationError, Exception)

        assert self.jsonConfigFileSerializationError.id == 1
        assert self.jsonConfigFileSerializationError.serializationFormat == "json"
        assert self.jsonConfigFileSerializationError.targetId == 42
        assert self.jsonConfigFileSerializationError.eventType == "jsonConfigFileSerializationError"
        assert self.jsonConfigFileSerializationError.event == "json config file serialization error"
        assert self.jsonConfigFileSerializationError.eventCode == 500
        assert self.jsonConfigFileSerializationError.classType == "JsonConfigFileSerializationError"
        assert self.jsonConfigFileSerializationError.className == "JsonConfigFileSerializationError"
        assert self.jsonConfigFileSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileSerializationError"
        assert defaultErr.event == "json config file serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonConfigFileSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileSerializationError.to_dict()
        createdError = JsonConfigFileSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileSerializationError.to_json()
        createdError = JsonConfigFileSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileSerializationError)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonConfigFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileSerializationError.to_bytes()
        createdError = JsonConfigFileSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileSerializationError)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonConfigFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileSerializationError.set_target_from_file, self.jsonConfigFileSerializationError.set_target_from_instance):
            self.jsonConfigFileSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationError.targetId == 55
            assert self.jsonConfigFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationError.targetClassName == "CustomFile"
            assert self.jsonConfigFileSerializationError.targetClassId == 12
            assert self.jsonConfigFileSerializationError.targetClassCode == 0x120
            assert self.jsonConfigFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileSerializationError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileSerializationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileSerializationError.targetId == 55
            assert self.jsonConfigFileSerializationError.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileSerializationError.lock()
        assert self.jsonConfigFileSerializationError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileSerializationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileSerializationError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileSerializationError.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileSerializationError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileSerializationError.targetFileName == "updated.json"
        assert self.jsonConfigFileSerializationError.targetFileSize == 88
        assert self.jsonConfigFileSerializationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileSerializationError.targetId == 43
        assert self.jsonConfigFileSerializationError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileSerializationError, attrName, new=badValue):
                assert self.jsonConfigFileSerializationError.check_attributes_conformity() == False
                assert self.jsonConfigFileSerializationError.to_dict() == {}
                assert str(self.jsonConfigFileSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileSerializationError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonConfigFileSerializationError.to_dict()
        checksum = self.jsonConfigFileSerializationError.checksum

        assert self.jsonConfigFileSerializationError.update(False) == False
        assert self.jsonConfigFileSerializationError.update({"unknownOnly": 123}) == False
        assert self.jsonConfigFileSerializationError.from_dict(False) == False
        assert self.jsonConfigFileSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileSerializationError, 'from_dict', return_value=False):
            assert self.jsonConfigFileSerializationError.from_dict(data) == False

        with patch.object(JsonFileSerializationError, 'to_dict', return_value=False):
            assert self.jsonConfigFileSerializationError.to_dict() == {}

        assert self.jsonConfigFileSerializationError.checksum == checksum

        self.jsonConfigFileSerializationError.lock()
        checksum = self.jsonConfigFileSerializationError.checksum
        assert self.jsonConfigFileSerializationError.update({"targetFileSize": 999}) == False
        assert self.jsonConfigFileSerializationError.from_dict(data) == False
        assert self.jsonConfigFileSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileSerializationError(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="json config file serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileSerializationError_identity",
            description="instance of json config file serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json config file serialization error of the core_identity",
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
                JsonConfigFileSerializationError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileSerializationError.__init_from_json__(instance.to_json()),
                JsonConfigFileSerializationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileSerializationError, FileEvent)
        assert isinstance(self.jsonConfigFileSerializationError, FileError)
        assert isinstance(self.jsonConfigFileSerializationError, FileSerializationError)
        assert isinstance(self.jsonConfigFileSerializationError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileSerializationError, JsonFileError)
        assert isinstance(self.jsonConfigFileSerializationError, JsonFileSerializationError)
        assert isinstance(self.jsonConfigFileSerializationError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileSerializationError, ConfigFileError)
        assert isinstance(self.jsonConfigFileSerializationError, ConfigFileSerializationError)
        assert isinstance(self.jsonConfigFileSerializationError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileSerializationError, JsonConfigFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileSerializationError.set_target_from_file, self.jsonConfigFileSerializationError.set_target_from_instance):
            self.jsonConfigFileSerializationError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationError.targetJsonIsValid == True
            assert self.jsonConfigFileSerializationError.targetJsonRootType == "object"
            assert self.jsonConfigFileSerializationError.targetJsonLength == 2

            checksum = self.jsonConfigFileSerializationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSerializationError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileSerializationError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileSerializationError, attrName, newValue)
            assert getattr(self.jsonConfigFileSerializationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSerializationError, attrName, badValue)

            assert getattr(self.jsonConfigFileSerializationError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileSerializationError, attrName)
            assert getattr(self.jsonConfigFileSerializationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSerializationError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSerializationError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == False
            assert self.jsonConfigFileSerializationError.to_dict() == {}
            assert str(self.jsonConfigFileSerializationError) == "class not conform"

            setattr(self.jsonConfigFileSerializationError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileSerializationError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileSerializationError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSerializationError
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

        for setTarget in (self.jsonConfigFileSerializationError.set_target_from_file, self.jsonConfigFileSerializationError.set_target_from_instance):
            self.jsonConfigFileSerializationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationError.targetConfigIsValid == True
            assert self.jsonConfigFileSerializationError.targetConfigFormat == "json"
            assert self.jsonConfigFileSerializationError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileSerializationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSerializationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileSerializationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileSerializationError, attrName, newValue)
            assert getattr(self.jsonConfigFileSerializationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSerializationError, attrName, badValue)

            assert getattr(self.jsonConfigFileSerializationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileSerializationError, attrName)
            assert getattr(self.jsonConfigFileSerializationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSerializationError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSerializationError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == False
            assert self.jsonConfigFileSerializationError.to_dict() == {}
            assert str(self.jsonConfigFileSerializationError) == "class not conform"

            setattr(self.jsonConfigFileSerializationError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileSerializationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileSerializationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSerializationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileSerializationError.to_dict()
        checksum = self.jsonConfigFileSerializationError.checksum

        assert self.jsonConfigFileSerializationError.update("not_a_dict") == False
        assert self.jsonConfigFileSerializationError.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileSerializationError.from_dict("not_a_dict") == False
        assert self.jsonConfigFileSerializationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSerializationError.checksum == checksum

        with mock.patch.object(JsonFileSerializationError, "to_dict", return_value=False):
            assert self.jsonConfigFileSerializationError.to_dict() == {}
        with mock.patch.object(JsonFileSerializationError, "from_dict", return_value=False):
            assert self.jsonConfigFileSerializationError.from_dict(data) == False
        with mock.patch.object(JsonFileSerializationError, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileSerializationError.check_attributes_conformity() == False

        self.jsonConfigFileSerializationError.lock()
        assert self.jsonConfigFileSerializationError.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSerializationError.from_dict(data) == False