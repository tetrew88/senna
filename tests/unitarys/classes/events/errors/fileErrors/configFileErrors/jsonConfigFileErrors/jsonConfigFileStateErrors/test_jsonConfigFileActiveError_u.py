"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileActiveError import *

class Test_jsonConfigFileActiveError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileActiveError

            attribute:
                jsonConfigFileActiveError: class to test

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
        self.jsonConfigFileActiveError = JsonConfigFileActiveError(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            event="json config file active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileActiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileActiveError)
        assert isinstance(self.jsonConfigFileActiveError, FileStateError)
        assert isinstance(self.jsonConfigFileActiveError, ClassStateError)
        assert isinstance(self.jsonConfigFileActiveError, ClassStateEvent)
        assert isinstance(self.jsonConfigFileActiveError, ClassError)
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileActiveError, ClassEvent)
        assert isinstance(self.jsonConfigFileActiveError, Error)
        assert isinstance(self.jsonConfigFileActiveError, Event)
        assert isinstance(self.jsonConfigFileActiveError, MainClass)
        assert isinstance(self.jsonConfigFileActiveError, Exception)

        assert self.jsonConfigFileActiveError.id == 1
        assert self.jsonConfigFileActiveError.stateName == "isActive"
        assert self.jsonConfigFileActiveError.oldState == "True"
        assert self.jsonConfigFileActiveError.newState == "False"
        assert self.jsonConfigFileActiveError.targetId == 42
        assert self.jsonConfigFileActiveError.eventType == "jsonConfigFileStateError"
        assert self.jsonConfigFileActiveError.event == "json config file active error"
        assert self.jsonConfigFileActiveError.eventCode == 409
        assert self.jsonConfigFileActiveError.classType == "JsonConfigFileActiveError"
        assert self.jsonConfigFileActiveError.className == "JsonConfigFileActiveError"
        assert self.jsonConfigFileActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStateError"
        assert defaultErr.event == "json config file active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonConfigFileActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileActiveError):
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
            JsonConfigFileActiveError(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileActiveError.to_dict()
        createdError = JsonConfigFileActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileActiveError.to_json()
        createdError = JsonConfigFileActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileActiveError.to_bytes()
        createdError = JsonConfigFileActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileActiveError.set_target_from_file, self.jsonConfigFileActiveError.set_target_from_instance):
            self.jsonConfigFileActiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActiveError.targetId == 55
            assert self.jsonConfigFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActiveError.targetClassName == "CustomFile"
            assert self.jsonConfigFileActiveError.targetClassId == 12
            assert self.jsonConfigFileActiveError.targetClassCode == 0x120
            assert self.jsonConfigFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActiveError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileActiveError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileActiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileActiveError.targetId == 55
            assert self.jsonConfigFileActiveError.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileActiveError.lock()
        assert self.jsonConfigFileActiveError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileActiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileActiveError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileActiveError.update({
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
        assert self.jsonConfigFileActiveError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileActiveError.targetFileName == "updated.json"
        assert self.jsonConfigFileActiveError.targetFileSize == 88
        assert self.jsonConfigFileActiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileActiveError.targetId == 43
        assert self.jsonConfigFileActiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileActiveError(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="json config file active error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileActiveError_identity",
            description="instance of json config file active error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file active error_identity",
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
                JsonConfigFileActiveError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileActiveError.__init_from_json__(instance.to_json()),
                JsonConfigFileActiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileActiveError, FileEvent)
        assert isinstance(self.jsonConfigFileActiveError, FileError)
        assert isinstance(self.jsonConfigFileActiveError, FileStateError)
        assert isinstance(self.jsonConfigFileActiveError, FileActiveError)
        assert isinstance(self.jsonConfigFileActiveError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileActiveError, JsonFileError)
        assert isinstance(self.jsonConfigFileActiveError, JsonFileStateError)
        assert isinstance(self.jsonConfigFileActiveError, JsonFileActiveError)
        assert isinstance(self.jsonConfigFileActiveError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileActiveError, ConfigFileError)
        assert isinstance(self.jsonConfigFileActiveError, ConfigFileStateError)
        assert isinstance(self.jsonConfigFileActiveError, ConfigFileActiveError)
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileActiveError, JsonConfigFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileActiveError.set_target_from_file, self.jsonConfigFileActiveError.set_target_from_instance):
            self.jsonConfigFileActiveError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActiveError.targetJsonIsValid == True
            assert self.jsonConfigFileActiveError.targetJsonRootType == "object"
            assert self.jsonConfigFileActiveError.targetJsonLength == 2

            checksum = self.jsonConfigFileActiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileActiveError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileActiveError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileActiveError, attrName, newValue)
            assert getattr(self.jsonConfigFileActiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileActiveError, attrName, badValue)

            assert getattr(self.jsonConfigFileActiveError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileActiveError, attrName)
            assert getattr(self.jsonConfigFileActiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileActiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileActiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileActiveError.check_attributes_conformity() == False
            assert self.jsonConfigFileActiveError.to_dict() == {}
            assert str(self.jsonConfigFileActiveError) == "class not conform"

            setattr(self.jsonConfigFileActiveError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileActiveError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileActiveError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileActiveError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileActiveError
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

        for setTarget in (self.jsonConfigFileActiveError.set_target_from_file, self.jsonConfigFileActiveError.set_target_from_instance):
            self.jsonConfigFileActiveError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActiveError.targetConfigIsValid == True
            assert self.jsonConfigFileActiveError.targetConfigFormat == "json"
            assert self.jsonConfigFileActiveError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileActiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileActiveError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileActiveError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActiveError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileActiveError, attrName, newValue)
            assert getattr(self.jsonConfigFileActiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileActiveError, attrName, badValue)

            assert getattr(self.jsonConfigFileActiveError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileActiveError, attrName)
            assert getattr(self.jsonConfigFileActiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileActiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileActiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileActiveError.check_attributes_conformity() == False
            assert self.jsonConfigFileActiveError.to_dict() == {}
            assert str(self.jsonConfigFileActiveError) == "class not conform"

            setattr(self.jsonConfigFileActiveError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileActiveError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileActiveError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileActiveError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileActiveError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileActiveError.to_dict()
        checksum = self.jsonConfigFileActiveError.checksum

        assert self.jsonConfigFileActiveError.update("not_a_dict") == False
        assert self.jsonConfigFileActiveError.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileActiveError.from_dict("not_a_dict") == False
        assert self.jsonConfigFileActiveError.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileActiveError.checksum == checksum

        with mock.patch.object(JsonFileActiveError, "to_dict", return_value=False):
            assert self.jsonConfigFileActiveError.to_dict() == {}
        with mock.patch.object(JsonFileActiveError, "from_dict", return_value=False):
            assert self.jsonConfigFileActiveError.from_dict(data) == False
        with mock.patch.object(JsonFileActiveError, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileActiveError.check_attributes_conformity() == False

        self.jsonConfigFileActiveError.lock()
        assert self.jsonConfigFileActiveError.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileActiveError.from_dict(data) == False