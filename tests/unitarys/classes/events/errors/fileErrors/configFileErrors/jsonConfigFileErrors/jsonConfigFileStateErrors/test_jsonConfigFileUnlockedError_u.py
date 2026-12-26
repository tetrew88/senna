"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileUnlockedError import *

class Test_jsonConfigFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileUnlockedError

            attribute:
                jsonConfigFileUnlockedError: class to test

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
        self.jsonConfigFileUnlockedError = JsonConfigFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="jsonConfigFileStateError",
            event="json config file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileUnlockedError)
        assert isinstance(self.jsonConfigFileUnlockedError, FileStateError)
        assert isinstance(self.jsonConfigFileUnlockedError, ClassStateError)
        assert isinstance(self.jsonConfigFileUnlockedError, ClassStateEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, ClassError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, ClassEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, Error)
        assert isinstance(self.jsonConfigFileUnlockedError, Event)
        assert isinstance(self.jsonConfigFileUnlockedError, MainClass)
        assert isinstance(self.jsonConfigFileUnlockedError, Exception)

        assert self.jsonConfigFileUnlockedError.id == 1
        assert self.jsonConfigFileUnlockedError.stateName == "readOnly"
        assert self.jsonConfigFileUnlockedError.oldState == "False"
        assert self.jsonConfigFileUnlockedError.newState == "True"
        assert self.jsonConfigFileUnlockedError.targetId == 42
        assert self.jsonConfigFileUnlockedError.eventType == "jsonConfigFileStateError"
        assert self.jsonConfigFileUnlockedError.event == "json config file unlocked error"
        assert self.jsonConfigFileUnlockedError.eventCode == 409
        assert self.jsonConfigFileUnlockedError.classType == "JsonConfigFileUnlockedError"
        assert self.jsonConfigFileUnlockedError.className == "JsonConfigFileUnlockedError"
        assert self.jsonConfigFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStateError"
        assert defaultErr.event == "json config file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonConfigFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            JsonConfigFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileUnlockedError.to_dict()
        createdError = JsonConfigFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileUnlockedError.to_json()
        createdError = JsonConfigFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileUnlockedError.to_bytes()
        createdError = JsonConfigFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileUnlockedError.set_target_from_file, self.jsonConfigFileUnlockedError.set_target_from_instance):
            self.jsonConfigFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlockedError.targetId == 55
            assert self.jsonConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlockedError.targetClassName == "CustomFile"
            assert self.jsonConfigFileUnlockedError.targetClassId == 12
            assert self.jsonConfigFileUnlockedError.targetClassCode == 0x120
            assert self.jsonConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileUnlockedError.targetId == 55
            assert self.jsonConfigFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileUnlockedError.lock()
        assert self.jsonConfigFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileUnlockedError.update({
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
        assert self.jsonConfigFileUnlockedError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileUnlockedError.targetFileName == "updated.json"
        assert self.jsonConfigFileUnlockedError.targetFileSize == 88
        assert self.jsonConfigFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileUnlockedError.targetId == 43
        assert self.jsonConfigFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="json config file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of json config file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file unlocked error_identity",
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
                JsonConfigFileUnlockedError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileUnlockedError.__init_from_json__(instance.to_json()),
                JsonConfigFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileUnlockedError, FileEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, FileError)
        assert isinstance(self.jsonConfigFileUnlockedError, FileStateError)
        assert isinstance(self.jsonConfigFileUnlockedError, FileUnlockedError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonFileError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonFileStateError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonFileUnlockedError)
        assert isinstance(self.jsonConfigFileUnlockedError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, ConfigFileError)
        assert isinstance(self.jsonConfigFileUnlockedError, ConfigFileStateError)
        assert isinstance(self.jsonConfigFileUnlockedError, ConfigFileUnlockedError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileUnlockedError, JsonConfigFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileUnlockedError.set_target_from_file, self.jsonConfigFileUnlockedError.set_target_from_instance):
            self.jsonConfigFileUnlockedError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlockedError.targetJsonIsValid == True
            assert self.jsonConfigFileUnlockedError.targetJsonRootType == "object"
            assert self.jsonConfigFileUnlockedError.targetJsonLength == 2

            checksum = self.jsonConfigFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUnlockedError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileUnlockedError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileUnlockedError, attrName, newValue)
            assert getattr(self.jsonConfigFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUnlockedError, attrName, badValue)

            assert getattr(self.jsonConfigFileUnlockedError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileUnlockedError, attrName)
            assert getattr(self.jsonConfigFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUnlockedError.check_attributes_conformity() == False
            assert self.jsonConfigFileUnlockedError.to_dict() == {}
            assert str(self.jsonConfigFileUnlockedError) == "class not conform"

            setattr(self.jsonConfigFileUnlockedError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUnlockedError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileUnlockedError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileUnlockedError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUnlockedError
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

        for setTarget in (self.jsonConfigFileUnlockedError.set_target_from_file, self.jsonConfigFileUnlockedError.set_target_from_instance):
            self.jsonConfigFileUnlockedError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlockedError.targetConfigIsValid == True
            assert self.jsonConfigFileUnlockedError.targetConfigFormat == "json"
            assert self.jsonConfigFileUnlockedError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUnlockedError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileUnlockedError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlockedError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileUnlockedError, attrName, newValue)
            assert getattr(self.jsonConfigFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUnlockedError, attrName, badValue)

            assert getattr(self.jsonConfigFileUnlockedError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileUnlockedError, attrName)
            assert getattr(self.jsonConfigFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUnlockedError.check_attributes_conformity() == False
            assert self.jsonConfigFileUnlockedError.to_dict() == {}
            assert str(self.jsonConfigFileUnlockedError) == "class not conform"

            setattr(self.jsonConfigFileUnlockedError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUnlockedError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileUnlockedError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileUnlockedError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUnlockedError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileUnlockedError.to_dict()
        checksum = self.jsonConfigFileUnlockedError.checksum

        assert self.jsonConfigFileUnlockedError.update("not_a_dict") == False
        assert self.jsonConfigFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileUnlockedError.from_dict("not_a_dict") == False
        assert self.jsonConfigFileUnlockedError.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUnlockedError.checksum == checksum

        with mock.patch.object(JsonFileUnlockedError, "to_dict", return_value=False):
            assert self.jsonConfigFileUnlockedError.to_dict() == {}
        with mock.patch.object(JsonFileUnlockedError, "from_dict", return_value=False):
            assert self.jsonConfigFileUnlockedError.from_dict(data) == False
        with mock.patch.object(JsonFileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileUnlockedError.check_attributes_conformity() == False

        self.jsonConfigFileUnlockedError.lock()
        assert self.jsonConfigFileUnlockedError.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUnlockedError.from_dict(data) == False