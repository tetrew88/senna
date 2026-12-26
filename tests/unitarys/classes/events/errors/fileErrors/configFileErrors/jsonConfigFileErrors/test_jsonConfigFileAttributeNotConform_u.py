"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAttributeNotConform import *

class Test_jsonConfigFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileAttributeNotConform

            attribute:
                jsonConfigFileAttributeNotConform: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_attributeName_conformity
                        check_expectedType_conformity
                        check_attributes_conformity
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileAttributeNotConform = JsonConfigFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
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
            event="json config file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonConfigFileAttributeNotConform)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ClassError)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ClassEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, Error)
        assert isinstance(self.jsonConfigFileAttributeNotConform, Event)
        assert isinstance(self.jsonConfigFileAttributeNotConform, MainClass)
        assert isinstance(self.jsonConfigFileAttributeNotConform, Exception)

        assert self.jsonConfigFileAttributeNotConform.attributeName == "priority"
        assert self.jsonConfigFileAttributeNotConform.expectedType == "int"
        assert self.jsonConfigFileAttributeNotConform.eventType == "jsonConfigFileError"
        assert self.jsonConfigFileAttributeNotConform.eventCode == 422
        assert self.jsonConfigFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "jsonConfigFileError"
        assert defaultErr.event == "json config file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonConfigFileAttributeNotConform.attributeName = "timeToLive"
        assert self.jsonConfigFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.jsonConfigFileAttributeNotConform.attributeName = 123

        self.jsonConfigFileAttributeNotConform.expectedType = "str"
        assert self.jsonConfigFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.jsonConfigFileAttributeNotConform.expectedType = 123

        self.jsonConfigFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.jsonConfigFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.jsonConfigFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileAttributeNotConform.to_dict()
        createdError = JsonConfigFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, JsonConfigFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = JsonConfigFileAttributeNotConform.__init_from_json__(self.jsonConfigFileAttributeNotConform.to_json())
        assert isinstance(createdError, JsonConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = JsonConfigFileAttributeNotConform.__init_from_bytes__(self.jsonConfigFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, JsonConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.jsonConfigFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.jsonConfigFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == True

        assert self.jsonConfigFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.jsonConfigFileAttributeNotConform.attributeName == "tags"
        assert self.jsonConfigFileAttributeNotConform.expectedType == "list"

        assert self.jsonConfigFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonConfigFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.jsonConfigFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = JsonConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonConfigFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.jsonConfigFileAttributeNotConform)
        self.jsonConfigFileAttributeNotConform._attributeName = 123
        assert self.jsonConfigFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.jsonConfigFileAttributeNotConform) == "class not conform"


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

        for setTarget in (self.jsonConfigFileAttributeNotConform.set_target_from_file, self.jsonConfigFileAttributeNotConform.set_target_from_instance):
            self.jsonConfigFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAttributeNotConform.targetId == 55
            assert self.jsonConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.jsonConfigFileAttributeNotConform.targetClassId == 12
            assert self.jsonConfigFileAttributeNotConform.targetClassCode == 0x120
            assert self.jsonConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileAttributeNotConform.targetId == 55
            assert self.jsonConfigFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileAttributeNotConform.lock()
        assert self.jsonConfigFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileAttributeNotConform.update({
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
        assert self.jsonConfigFileAttributeNotConform.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileAttributeNotConform.targetFileName == "updated.json"
        assert self.jsonConfigFileAttributeNotConform.targetFileSize == 88
        assert self.jsonConfigFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileAttributeNotConform.targetId == 43
        assert self.jsonConfigFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileAttributeNotConform, attrName, new=badValue):
                assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonConfigFileAttributeNotConform.to_dict() == {}
                assert str(self.jsonConfigFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileAttributeNotConform)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.jsonConfigFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.jsonConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonConfigFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.jsonConfigFileAttributeNotConform.to_dict()
        checksum = self.jsonConfigFileAttributeNotConform.checksum

        assert self.jsonConfigFileAttributeNotConform.update(False) == False
        assert self.jsonConfigFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.jsonConfigFileAttributeNotConform.from_dict(False) == False

        with patch.object(JsonFileAttributeNotConform, 'from_dict', return_value=False):
            assert self.jsonConfigFileAttributeNotConform.from_dict(data) == False

        with patch.object(JsonFileAttributeNotConform, 'to_dict', return_value=False):
            assert self.jsonConfigFileAttributeNotConform.to_dict() == {}

        assert self.jsonConfigFileAttributeNotConform.checksum == checksum

        self.jsonConfigFileAttributeNotConform.lock()
        checksum = self.jsonConfigFileAttributeNotConform.checksum
        assert self.jsonConfigFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.jsonConfigFileAttributeNotConform.from_dict(data) == False
        assert self.jsonConfigFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            event="json config file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of json config file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file attribute not conform error_identity",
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
                JsonConfigFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                JsonConfigFileAttributeNotConform.__init_from_json__(instance.to_json()),
                JsonConfigFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileAttributeNotConform, FileEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, FileError)
        assert isinstance(self.jsonConfigFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonFileEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonFileError)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonFileAttributeNotConform)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ConfigFileError)
        assert isinstance(self.jsonConfigFileAttributeNotConform, ConfigFileAttributeNotConform)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAttributeNotConform, JsonConfigFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileAttributeNotConform.set_target_from_file, self.jsonConfigFileAttributeNotConform.set_target_from_instance):
            self.jsonConfigFileAttributeNotConform.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAttributeNotConform.targetJsonIsValid == True
            assert self.jsonConfigFileAttributeNotConform.targetJsonRootType == "object"
            assert self.jsonConfigFileAttributeNotConform.targetJsonLength == 2

            checksum = self.jsonConfigFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAttributeNotConform.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileAttributeNotConform()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileAttributeNotConform, attrName, newValue)
            assert getattr(self.jsonConfigFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAttributeNotConform, attrName, badValue)

            assert getattr(self.jsonConfigFileAttributeNotConform, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileAttributeNotConform, attrName)
            assert getattr(self.jsonConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False
            assert self.jsonConfigFileAttributeNotConform.to_dict() == {}
            assert str(self.jsonConfigFileAttributeNotConform) == "class not conform"

            setattr(self.jsonConfigFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileAttributeNotConform.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileAttributeNotConform.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAttributeNotConform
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

        for setTarget in (self.jsonConfigFileAttributeNotConform.set_target_from_file, self.jsonConfigFileAttributeNotConform.set_target_from_instance):
            self.jsonConfigFileAttributeNotConform.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAttributeNotConform.targetConfigIsValid == True
            assert self.jsonConfigFileAttributeNotConform.targetConfigFormat == "json"
            assert self.jsonConfigFileAttributeNotConform.targetConfigIsComplete == True

            checksum = self.jsonConfigFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAttributeNotConform.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileAttributeNotConform()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAttributeNotConform(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileAttributeNotConform, attrName, newValue)
            assert getattr(self.jsonConfigFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAttributeNotConform, attrName, badValue)

            assert getattr(self.jsonConfigFileAttributeNotConform, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileAttributeNotConform, attrName)
            assert getattr(self.jsonConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False
            assert self.jsonConfigFileAttributeNotConform.to_dict() == {}
            assert str(self.jsonConfigFileAttributeNotConform) == "class not conform"

            setattr(self.jsonConfigFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileAttributeNotConform.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileAttributeNotConform.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAttributeNotConform
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileAttributeNotConform.to_dict()
        checksum = self.jsonConfigFileAttributeNotConform.checksum

        assert self.jsonConfigFileAttributeNotConform.update("not_a_dict") == False
        assert self.jsonConfigFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.jsonConfigFileAttributeNotConform.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAttributeNotConform.checksum == checksum

        with mock.patch.object(JsonFileAttributeNotConform, "to_dict", return_value=False):
            assert self.jsonConfigFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(JsonFileAttributeNotConform, "from_dict", return_value=False):
            assert self.jsonConfigFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(JsonFileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileAttributeNotConform.check_attributes_conformity() == False

        self.jsonConfigFileAttributeNotConform.lock()
        assert self.jsonConfigFileAttributeNotConform.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAttributeNotConform.from_dict(data) == False