"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileNotConform import *

class Test_jsonConfigFileNotConform_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileNotConform

            attribute:
                jsonConfigFileNotConform: class to test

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
        self.jsonConfigFileNotConform = JsonConfigFileNotConform(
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
            event="json config file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileNotConform, JsonConfigFileNotConform)
        assert isinstance(self.jsonConfigFileNotConform, ClassNotConform)
        assert isinstance(self.jsonConfigFileNotConform, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileNotConform, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileNotConform, ClassError)
        assert isinstance(self.jsonConfigFileNotConform, ClassEvent)
        assert isinstance(self.jsonConfigFileNotConform, Error)
        assert isinstance(self.jsonConfigFileNotConform, Event)
        assert isinstance(self.jsonConfigFileNotConform, MainClass)
        assert isinstance(self.jsonConfigFileNotConform, Exception)

        assert self.jsonConfigFileNotConform.id == 1
        assert self.jsonConfigFileNotConform.targetId == 42
        assert self.jsonConfigFileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileNotConform.eventType == "jsonConfigFileError"
        assert self.jsonConfigFileNotConform.event == "json config file not conform"
        assert self.jsonConfigFileNotConform.eventCode == 422
        assert self.jsonConfigFileNotConform.classType == "JsonConfigFileNotConform"
        assert self.jsonConfigFileNotConform.className == "JsonConfigFileNotConform"
        assert self.jsonConfigFileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileError"
        assert defaultErr.event == "json config file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "JsonConfigFileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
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
            JsonConfigFileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileNotConform.to_dict()
        createdError = JsonConfigFileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.event == "json config file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileNotConform.to_json()
        createdError = JsonConfigFileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileNotConform.to_bytes()
        createdError = JsonConfigFileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.eventType == "jsonConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileNotConform.set_target_from_file, self.jsonConfigFileNotConform.set_target_from_instance):
            self.jsonConfigFileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileNotConform.targetId == 55
            assert self.jsonConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileNotConform.targetClassName == "CustomFile"
            assert self.jsonConfigFileNotConform.targetClassId == 12
            assert self.jsonConfigFileNotConform.targetClassCode == 0x120
            assert self.jsonConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileNotConform.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileNotConform.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileNotConform.targetId == 55
            assert self.jsonConfigFileNotConform.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileNotConform.lock()
        assert self.jsonConfigFileNotConform.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileNotConform.update({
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
        assert self.jsonConfigFileNotConform.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileNotConform.targetFileName == "updated.json"
        assert self.jsonConfigFileNotConform.targetFileSize == 88
        assert self.jsonConfigFileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileNotConform.targetId == 43
        assert self.jsonConfigFileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileNotConform, attrName, new=badValue):
                assert self.jsonConfigFileNotConform.check_attributes_conformity() == False
                assert self.jsonConfigFileNotConform.to_dict() == {}
                assert str(self.jsonConfigFileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileNotConform)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonConfigFileNotConform.to_dict()
        checksum = self.jsonConfigFileNotConform.checksum

        assert self.jsonConfigFileNotConform.update(False) == False
        assert self.jsonConfigFileNotConform.update({"unknownOnly": 123}) == False
        assert self.jsonConfigFileNotConform.from_dict(False) == False
        assert self.jsonConfigFileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileNotConform, 'from_dict', return_value=False):
            assert self.jsonConfigFileNotConform.from_dict(data) == False

        with patch.object(JsonFileNotConform, 'to_dict', return_value=False):
            assert self.jsonConfigFileNotConform.to_dict() == {}

        assert self.jsonConfigFileNotConform.checksum == checksum

        self.jsonConfigFileNotConform.lock()
        checksum = self.jsonConfigFileNotConform.checksum
        assert self.jsonConfigFileNotConform.update({"targetFileSize": 999}) == False
        assert self.jsonConfigFileNotConform.from_dict(data) == False
        assert self.jsonConfigFileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileNotConform(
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
            event="json config file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of json config file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file not conform error_identity",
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
                JsonConfigFileNotConform.__init_from_dict__(instance.to_dict()),
                JsonConfigFileNotConform.__init_from_json__(instance.to_json()),
                JsonConfigFileNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileNotConform, FileEvent)
        assert isinstance(self.jsonConfigFileNotConform, FileError)
        assert isinstance(self.jsonConfigFileNotConform, FileNotConform)
        assert isinstance(self.jsonConfigFileNotConform, JsonFileEvent)
        assert isinstance(self.jsonConfigFileNotConform, JsonFileError)
        assert isinstance(self.jsonConfigFileNotConform, JsonFileNotConform)
        assert isinstance(self.jsonConfigFileNotConform, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileNotConform, ConfigFileError)
        assert isinstance(self.jsonConfigFileNotConform, ConfigFileNotConform)
        assert isinstance(self.jsonConfigFileNotConform, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileNotConform, JsonConfigFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileNotConform.set_target_from_file, self.jsonConfigFileNotConform.set_target_from_instance):
            self.jsonConfigFileNotConform.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileNotConform.targetJsonIsValid == True
            assert self.jsonConfigFileNotConform.targetJsonRootType == "object"
            assert self.jsonConfigFileNotConform.targetJsonLength == 2

            checksum = self.jsonConfigFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileNotConform.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileNotConform()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileNotConform, attrName, newValue)
            assert getattr(self.jsonConfigFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileNotConform, attrName, badValue)

            assert getattr(self.jsonConfigFileNotConform, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileNotConform, attrName)
            assert getattr(self.jsonConfigFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == False
            assert self.jsonConfigFileNotConform.to_dict() == {}
            assert str(self.jsonConfigFileNotConform) == "class not conform"

            setattr(self.jsonConfigFileNotConform, f"_{attrName}", goodValue)
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileNotConform.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileNotConform.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileNotConform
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

        for setTarget in (self.jsonConfigFileNotConform.set_target_from_file, self.jsonConfigFileNotConform.set_target_from_instance):
            self.jsonConfigFileNotConform.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileNotConform.targetConfigIsValid == True
            assert self.jsonConfigFileNotConform.targetConfigFormat == "json"
            assert self.jsonConfigFileNotConform.targetConfigIsComplete == True

            checksum = self.jsonConfigFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileNotConform.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileNotConform()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileNotConform(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileNotConform, attrName, newValue)
            assert getattr(self.jsonConfigFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileNotConform, attrName, badValue)

            assert getattr(self.jsonConfigFileNotConform, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileNotConform, attrName)
            assert getattr(self.jsonConfigFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == False
            assert self.jsonConfigFileNotConform.to_dict() == {}
            assert str(self.jsonConfigFileNotConform) == "class not conform"

            setattr(self.jsonConfigFileNotConform, f"_{attrName}", goodValue)
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileNotConform.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileNotConform.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileNotConform
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileNotConform.to_dict()
        checksum = self.jsonConfigFileNotConform.checksum

        assert self.jsonConfigFileNotConform.update("not_a_dict") == False
        assert self.jsonConfigFileNotConform.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileNotConform.from_dict("not_a_dict") == False
        assert self.jsonConfigFileNotConform.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileNotConform.checksum == checksum

        with mock.patch.object(JsonFileNotConform, "to_dict", return_value=False):
            assert self.jsonConfigFileNotConform.to_dict() == {}
        with mock.patch.object(JsonFileNotConform, "from_dict", return_value=False):
            assert self.jsonConfigFileNotConform.from_dict(data) == False
        with mock.patch.object(JsonFileNotConform, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileNotConform.check_attributes_conformity() == False

        self.jsonConfigFileNotConform.lock()
        assert self.jsonConfigFileNotConform.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileNotConform.from_dict(data) == False