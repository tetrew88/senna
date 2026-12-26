"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAttributeNotConform import *

class Test_configFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the ConfigFileAttributeNotConform

            attribute:
                configFileAttributeNotConform: class to test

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
        self.configFileAttributeNotConform = ConfigFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileError",
            event="config file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileAttributeNotConform",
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
        assert isinstance(self.configFileAttributeNotConform, ConfigFileAttributeNotConform)
        assert isinstance(self.configFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.configFileAttributeNotConform, ConfigFileError)
        assert isinstance(self.configFileAttributeNotConform, ConfigFileEvent)
        assert isinstance(self.configFileAttributeNotConform, ClassError)
        assert isinstance(self.configFileAttributeNotConform, ClassEvent)
        assert isinstance(self.configFileAttributeNotConform, Error)
        assert isinstance(self.configFileAttributeNotConform, Event)
        assert isinstance(self.configFileAttributeNotConform, MainClass)
        assert isinstance(self.configFileAttributeNotConform, Exception)

        assert self.configFileAttributeNotConform.attributeName == "priority"
        assert self.configFileAttributeNotConform.expectedType == "int"
        assert self.configFileAttributeNotConform.eventType == "configFileError"
        assert self.configFileAttributeNotConform.eventCode == 422
        assert self.configFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "configFileError"
        assert defaultErr.event == "config file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.configFileAttributeNotConform.attributeName = "timeToLive"
        assert self.configFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.configFileAttributeNotConform.attributeName = 123

        self.configFileAttributeNotConform.expectedType = "str"
        assert self.configFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.configFileAttributeNotConform.expectedType = 123

        self.configFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.configFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.configFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileAttributeNotConform.to_dict()
        createdError = ConfigFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = ConfigFileAttributeNotConform.__init_from_json__(self.configFileAttributeNotConform.to_json())
        assert isinstance(createdError, ConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = ConfigFileAttributeNotConform.__init_from_bytes__(self.configFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, ConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.configFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.configFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.configFileAttributeNotConform.check_attributes_conformity() == True

        assert self.configFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.configFileAttributeNotConform.attributeName == "tags"
        assert self.configFileAttributeNotConform.expectedType == "list"

        assert self.configFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.configFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.configFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = ConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.configFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.configFileAttributeNotConform)
        self.configFileAttributeNotConform._attributeName = 123
        assert self.configFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.configFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.configFileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileAttributeNotConform.set_target_from_file, self.configFileAttributeNotConform.set_target_from_instance):
            self.configFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileAttributeNotConform.targetId == 55
            assert self.configFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.configFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.configFileAttributeNotConform.targetClassId == 12
            assert self.configFileAttributeNotConform.targetClassCode == 0x120
            assert self.configFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.configFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.configFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.configFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileAttributeNotConform.targetId == 55
            assert self.configFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.configFileAttributeNotConform.lock()
        assert self.configFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.configFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileAttributeNotConform.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileAttributeNotConform.targetFilePath == "data/updated.toml"
        assert self.configFileAttributeNotConform.targetFileName == "updated.toml"
        assert self.configFileAttributeNotConform.targetFileSize == 88
        assert self.configFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileAttributeNotConform.targetId == 43
        assert self.configFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileAttributeNotConform, attrName, new=badValue):
                assert self.configFileAttributeNotConform.check_attributes_conformity() == False
                assert self.configFileAttributeNotConform.to_dict() == {}
                assert str(self.configFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.configFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileAttributeNotConform)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.configFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.configFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.configFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.configFileAttributeNotConform.check_attributes_conformity() == False
                assert self.configFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.configFileAttributeNotConform.to_dict()
        checksum = self.configFileAttributeNotConform.checksum

        assert self.configFileAttributeNotConform.update(False) == False
        assert self.configFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.configFileAttributeNotConform.from_dict(False) == False

        with patch.object(FileAttributeNotConform, 'from_dict', return_value=False):
            assert self.configFileAttributeNotConform.from_dict(data) == False

        with patch.object(FileAttributeNotConform, 'to_dict', return_value=False):
            assert self.configFileAttributeNotConform.to_dict() == {}

        assert self.configFileAttributeNotConform.checksum == checksum

        self.configFileAttributeNotConform.lock()
        checksum = self.configFileAttributeNotConform.checksum
        assert self.configFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.configFileAttributeNotConform.from_dict(data) == False
        assert self.configFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            event="config file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of config file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file attribute not conform error_identity",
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
                ConfigFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                ConfigFileAttributeNotConform.__init_from_json__(instance.to_json()),
                ConfigFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileAttributeNotConform, FileEvent)
        assert isinstance(self.configFileAttributeNotConform, FileError)
        assert isinstance(self.configFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.configFileAttributeNotConform, ConfigFileEvent)
        assert isinstance(self.configFileAttributeNotConform, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileAttributeNotConform.set_target_from_file, self.configFileAttributeNotConform.set_target_from_instance):
            self.configFileAttributeNotConform.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.configFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.configFileAttributeNotConform.targetConfigIsValid == True
            assert self.configFileAttributeNotConform.targetConfigFormat == "toml"
            assert self.configFileAttributeNotConform.targetConfigIsComplete == True

            checksum = self.configFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.configFileAttributeNotConform.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileAttributeNotConform()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileAttributeNotConform(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileAttributeNotConform, attrName, newValue)
            assert getattr(self.configFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileAttributeNotConform, attrName, badValue)

            assert getattr(self.configFileAttributeNotConform, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileAttributeNotConform, attrName)
            assert getattr(self.configFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.configFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.configFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.configFileAttributeNotConform.check_attributes_conformity() == False
            assert self.configFileAttributeNotConform.to_dict() == {}
            assert str(self.configFileAttributeNotConform) == "class not conform"

            setattr(self.configFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.configFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileAttributeNotConform.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileAttributeNotConform.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileAttributeNotConform
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileAttributeNotConform.to_dict()
        checksum = self.configFileAttributeNotConform.checksum

        assert self.configFileAttributeNotConform.update("not_a_dict") == False
        assert self.configFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.configFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.configFileAttributeNotConform.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileAttributeNotConform.checksum == checksum

        with mock.patch.object(FileAttributeNotConform, "to_dict", return_value=False):
            assert self.configFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(FileAttributeNotConform, "from_dict", return_value=False):
            assert self.configFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(FileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.configFileAttributeNotConform.check_attributes_conformity() == False

        self.configFileAttributeNotConform.lock()
        assert self.configFileAttributeNotConform.update({"targetConfigIsValid": False}) == False
        assert self.configFileAttributeNotConform.from_dict(data) == False