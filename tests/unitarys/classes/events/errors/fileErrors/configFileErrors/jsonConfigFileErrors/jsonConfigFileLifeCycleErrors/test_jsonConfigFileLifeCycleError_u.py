"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileLifeCycleError import *

class Test_jsonConfigFileLifeCycleError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileLifeCycleError

            attribute:
                jsonConfigFileLifeCycleError: class to test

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
        self.jsonConfigFileLifeCycleError = JsonConfigFileLifeCycleError(
            id=1,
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
            eventType="jsonConfigFileLifeCycleError",
            event="json config file life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileLifeCycleError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileLifeCycleError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonConfigFileLifeCycleError)
        assert isinstance(self.jsonConfigFileLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.jsonConfigFileLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, ClassError)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, ClassEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, Error)
        assert isinstance(self.jsonConfigFileLifeCycleError, Event)
        assert isinstance(self.jsonConfigFileLifeCycleError, MainClass)
        assert isinstance(self.jsonConfigFileLifeCycleError, Exception)

        assert self.jsonConfigFileLifeCycleError.id == 1
        assert self.jsonConfigFileLifeCycleError.targetId == 42
        assert self.jsonConfigFileLifeCycleError.eventType == "jsonConfigFileLifeCycleError"
        assert self.jsonConfigFileLifeCycleError.event == "json config file life cycle error"
        assert self.jsonConfigFileLifeCycleError.eventCode == 500
        assert self.jsonConfigFileLifeCycleError.classType == "JsonConfigFileLifeCycleError"
        assert self.jsonConfigFileLifeCycleError.className == "JsonConfigFileLifeCycleError"
        assert self.jsonConfigFileLifeCycleError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileLifeCycleError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileLifeCycleError"
        assert defaultErr.event == "json config file life cycle error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonConfigFileLifeCycleError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            JsonConfigFileLifeCycleError(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileLifeCycleError.to_dict()
        createdError = JsonConfigFileLifeCycleError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileLifeCycleError.to_json()
        createdError = JsonConfigFileLifeCycleError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileLifeCycleError)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileLifeCycleError.to_bytes()
        createdError = JsonConfigFileLifeCycleError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileLifeCycleError)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileLifeCycleError.set_target_from_file, self.jsonConfigFileLifeCycleError.set_target_from_instance):
            self.jsonConfigFileLifeCycleError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleError.targetId == 55
            assert self.jsonConfigFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleError.targetClassName == "CustomFile"
            assert self.jsonConfigFileLifeCycleError.targetClassId == 12
            assert self.jsonConfigFileLifeCycleError.targetClassCode == 0x120
            assert self.jsonConfigFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileLifeCycleError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileLifeCycleError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileLifeCycleError.targetId == 55
            assert self.jsonConfigFileLifeCycleError.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileLifeCycleError.lock()
        assert self.jsonConfigFileLifeCycleError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileLifeCycleError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileLifeCycleError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileLifeCycleError.update({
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
        assert self.jsonConfigFileLifeCycleError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileLifeCycleError.targetFileName == "updated.json"
        assert self.jsonConfigFileLifeCycleError.targetFileSize == 88
        assert self.jsonConfigFileLifeCycleError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileLifeCycleError.targetId == 43
        assert self.jsonConfigFileLifeCycleError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileLifeCycleError, attrName, new=badValue):
                assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == False
                assert self.jsonConfigFileLifeCycleError.to_dict() == {}
                assert str(self.jsonConfigFileLifeCycleError) == "class not conform"

        with patch.object(ClassLifeCycleError, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileLifeCycleError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonConfigFileLifeCycleError.to_dict()
        checksum = self.jsonConfigFileLifeCycleError.checksum

        assert self.jsonConfigFileLifeCycleError.update(False) == False
        assert self.jsonConfigFileLifeCycleError.update({"unknownOnly": 123}) == False
        assert self.jsonConfigFileLifeCycleError.from_dict(False) == False
        assert self.jsonConfigFileLifeCycleError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileLifeCycleError, 'from_dict', return_value=False):
            assert self.jsonConfigFileLifeCycleError.from_dict(data) == False

        with patch.object(JsonFileLifeCycleError, 'to_dict', return_value=False):
            assert self.jsonConfigFileLifeCycleError.to_dict() == {}

        assert self.jsonConfigFileLifeCycleError.checksum == checksum

        self.jsonConfigFileLifeCycleError.lock()
        checksum = self.jsonConfigFileLifeCycleError.checksum
        assert self.jsonConfigFileLifeCycleError.update({"targetFileSize": 999}) == False
        assert self.jsonConfigFileLifeCycleError.from_dict(data) == False
        assert self.jsonConfigFileLifeCycleError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileLifeCycleError(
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
            eventType="fileLifeCycleError_identity",
            event="json config file life cycle error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLifeCycleError_identity",
            description="instance of json config file life cycle error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json config file life cycle error of the core_identity",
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
                JsonConfigFileLifeCycleError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileLifeCycleError.__init_from_json__(instance.to_json()),
                JsonConfigFileLifeCycleError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileLifeCycleError, FileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, FileError)
        assert isinstance(self.jsonConfigFileLifeCycleError, FileLifeCycleError)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonFileError)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonFileLifeCycleError)
        assert isinstance(self.jsonConfigFileLifeCycleError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, ConfigFileError)
        assert isinstance(self.jsonConfigFileLifeCycleError, ConfigFileLifeCycleError)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleError, JsonConfigFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileLifeCycleError.set_target_from_file, self.jsonConfigFileLifeCycleError.set_target_from_instance):
            self.jsonConfigFileLifeCycleError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleError.targetJsonIsValid == True
            assert self.jsonConfigFileLifeCycleError.targetJsonRootType == "object"
            assert self.jsonConfigFileLifeCycleError.targetJsonLength == 2

            checksum = self.jsonConfigFileLifeCycleError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLifeCycleError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileLifeCycleError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileLifeCycleError, attrName, newValue)
            assert getattr(self.jsonConfigFileLifeCycleError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLifeCycleError, attrName, badValue)

            assert getattr(self.jsonConfigFileLifeCycleError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileLifeCycleError, attrName)
            assert getattr(self.jsonConfigFileLifeCycleError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLifeCycleError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLifeCycleError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == False
            assert self.jsonConfigFileLifeCycleError.to_dict() == {}
            assert str(self.jsonConfigFileLifeCycleError) == "class not conform"

            setattr(self.jsonConfigFileLifeCycleError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileLifeCycleError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileLifeCycleError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLifeCycleError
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

        for setTarget in (self.jsonConfigFileLifeCycleError.set_target_from_file, self.jsonConfigFileLifeCycleError.set_target_from_instance):
            self.jsonConfigFileLifeCycleError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleError.targetConfigIsValid == True
            assert self.jsonConfigFileLifeCycleError.targetConfigFormat == "json"
            assert self.jsonConfigFileLifeCycleError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileLifeCycleError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLifeCycleError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileLifeCycleError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileLifeCycleError, attrName, newValue)
            assert getattr(self.jsonConfigFileLifeCycleError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLifeCycleError, attrName, badValue)

            assert getattr(self.jsonConfigFileLifeCycleError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileLifeCycleError, attrName)
            assert getattr(self.jsonConfigFileLifeCycleError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLifeCycleError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLifeCycleError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == False
            assert self.jsonConfigFileLifeCycleError.to_dict() == {}
            assert str(self.jsonConfigFileLifeCycleError) == "class not conform"

            setattr(self.jsonConfigFileLifeCycleError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileLifeCycleError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileLifeCycleError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLifeCycleError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileLifeCycleError.to_dict()
        checksum = self.jsonConfigFileLifeCycleError.checksum

        assert self.jsonConfigFileLifeCycleError.update("not_a_dict") == False
        assert self.jsonConfigFileLifeCycleError.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileLifeCycleError.from_dict("not_a_dict") == False
        assert self.jsonConfigFileLifeCycleError.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLifeCycleError.checksum == checksum

        with mock.patch.object(JsonFileLifeCycleError, "to_dict", return_value=False):
            assert self.jsonConfigFileLifeCycleError.to_dict() == {}
        with mock.patch.object(JsonFileLifeCycleError, "from_dict", return_value=False):
            assert self.jsonConfigFileLifeCycleError.from_dict(data) == False
        with mock.patch.object(JsonFileLifeCycleError, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileLifeCycleError.check_attributes_conformity() == False

        self.jsonConfigFileLifeCycleError.lock()
        assert self.jsonConfigFileLifeCycleError.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLifeCycleError.from_dict(data) == False