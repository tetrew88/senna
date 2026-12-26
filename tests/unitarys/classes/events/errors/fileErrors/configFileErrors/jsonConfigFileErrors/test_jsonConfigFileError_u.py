"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileError import *

class Test_jsonConfigFileError_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileError

            attribute:
                jsonConfigFileError: class to test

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
        self.jsonConfigFileError = JsonConfigFileError(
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
            eventType="jsonConfigFileError",
            event="json config file error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileError, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileError, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileError, ClassError)
        assert isinstance(self.jsonConfigFileError, ClassEvent)
        assert isinstance(self.jsonConfigFileError, Error)
        assert isinstance(self.jsonConfigFileError, Event)
        assert isinstance(self.jsonConfigFileError, MainClass)
        assert isinstance(self.jsonConfigFileError, Exception)

        assert self.jsonConfigFileError.id == 1
        assert self.jsonConfigFileError.targetId == 42
        assert self.jsonConfigFileError.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileError.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileError.targetClassId == 10
        assert self.jsonConfigFileError.targetClassCode == 0x100
        assert self.jsonConfigFileError.eventId == 20
        assert self.jsonConfigFileError.eventType == "jsonConfigFileError"
        assert self.jsonConfigFileError.event == "json config file error"
        assert self.jsonConfigFileError.eventCode == 500
        assert self.jsonConfigFileError.eventLevel == 3
        assert self.jsonConfigFileError.classType == "JsonConfigFileError"
        assert self.jsonConfigFileError.className == "JsonConfigFileError"
        assert self.jsonConfigFileError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileError"
        assert defaultErr.event == "json config file error"
        assert defaultErr.classType == "JsonConfigFileError"
        assert defaultErr.isConform == True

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
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonConfigFileError(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            JsonConfigFileError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileError.to_dict()
        createdError = JsonConfigFileError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileError.to_json()
        createdError = JsonConfigFileError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.jsonConfigFileError.targetId
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileError.to_bytes()
        createdError = JsonConfigFileError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.jsonConfigFileError.targetId
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileError.set_target_from_file, self.jsonConfigFileError.set_target_from_instance):
            self.jsonConfigFileError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileError.targetId == 55
            assert self.jsonConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileError.targetClassName == "CustomFile"
            assert self.jsonConfigFileError.targetClassId == 12
            assert self.jsonConfigFileError.targetClassCode == 0x120
            assert self.jsonConfigFileError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileError.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileError.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileError.targetId == 55
            assert self.jsonConfigFileError.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileError.lock()
        assert self.jsonConfigFileError.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileError.update({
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
        assert self.jsonConfigFileError.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileError.targetFileName == "updated.json"
        assert self.jsonConfigFileError.targetFileSize == 88
        assert self.jsonConfigFileError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileError.targetId == 43
        assert self.jsonConfigFileError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileError(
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
            eventType="fileError_identity",
            event="json config file error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileError_identity",
            description="instance of json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json config file error of the core_identity",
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
                JsonConfigFileError.__init_from_dict__(instance.to_dict()),
                JsonConfigFileError.__init_from_json__(instance.to_json()),
                JsonConfigFileError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileError, FileEvent)
        assert isinstance(self.jsonConfigFileError, FileError)
        assert isinstance(self.jsonConfigFileError, JsonFileEvent)
        assert isinstance(self.jsonConfigFileError, JsonFileError)
        assert isinstance(self.jsonConfigFileError, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileError, ConfigFileError)
        assert isinstance(self.jsonConfigFileError, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileError.set_target_from_file, self.jsonConfigFileError.set_target_from_instance):
            self.jsonConfigFileError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileError.targetJsonIsValid == True
            assert self.jsonConfigFileError.targetJsonRootType == "object"
            assert self.jsonConfigFileError.targetJsonLength == 2

            checksum = self.jsonConfigFileError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileError, attrName, newValue)
            assert getattr(self.jsonConfigFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileError, attrName, badValue)

            assert getattr(self.jsonConfigFileError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileError, attrName)
            assert getattr(self.jsonConfigFileError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileError.check_attributes_conformity() == False
            assert self.jsonConfigFileError.to_dict() == {}
            assert str(self.jsonConfigFileError) == "class not conform"

            setattr(self.jsonConfigFileError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileError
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

        for setTarget in (self.jsonConfigFileError.set_target_from_file, self.jsonConfigFileError.set_target_from_instance):
            self.jsonConfigFileError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileError.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileError.targetConfigIsValid == True
            assert self.jsonConfigFileError.targetConfigFormat == "json"
            assert self.jsonConfigFileError.targetConfigIsComplete == True

            checksum = self.jsonConfigFileError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileError, attrName, newValue)
            assert getattr(self.jsonConfigFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileError, attrName, badValue)

            assert getattr(self.jsonConfigFileError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileError, attrName)
            assert getattr(self.jsonConfigFileError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileError, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileError, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileError.check_attributes_conformity() == False
            assert self.jsonConfigFileError.to_dict() == {}
            assert str(self.jsonConfigFileError) == "class not conform"

            setattr(self.jsonConfigFileError, f"_{attrName}", goodValue)
            assert self.jsonConfigFileError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)