"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.configFileTagsError import *

class Test_configFileTagsError_u(unittest.TestCase):
    """
        testing class of the ConfigFileTagsError

            attribute:
                configFileTagsError: class to test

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
        self.configFileTagsError = ConfigFileTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="configFileTagsError",
            event="config file tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTagsError, ConfigFileTagsError)
        assert isinstance(self.configFileTagsError, ClassTagsError)
        assert isinstance(self.configFileTagsError, ClassTagsEvent)
        assert isinstance(self.configFileTagsError, ClassError)
        assert isinstance(self.configFileTagsError, ConfigFileError)
        assert isinstance(self.configFileTagsError, ConfigFileEvent)
        assert isinstance(self.configFileTagsError, ClassEvent)
        assert isinstance(self.configFileTagsError, Error)
        assert isinstance(self.configFileTagsError, Event)
        assert isinstance(self.configFileTagsError, MainClass)
        assert isinstance(self.configFileTagsError, Exception)

        assert self.configFileTagsError.id == 1
        assert self.configFileTagsError.tagAction == "add"
        assert self.configFileTagsError.targetTag == "critical"
        assert self.configFileTagsError.targetId == 42
        assert self.configFileTagsError.eventType == "configFileTagsError"
        assert self.configFileTagsError.event == "config file tags error"
        assert self.configFileTagsError.eventCode == 500
        assert self.configFileTagsError.classType == "ConfigFileTagsError"
        assert self.configFileTagsError.className == "ConfigFileTagsError"
        assert self.configFileTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileTagsError"
        assert defaultErr.event == "config file tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ConfigFileTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTagsError.to_dict()
        createdError = ConfigFileTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTagsError.to_json()
        createdError = ConfigFileTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileTagsError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTagsError.to_bytes()
        createdError = ConfigFileTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileTagsError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileTagsError.set_target_from_file, self.configFileTagsError.set_target_from_instance):
            self.configFileTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsError.targetId == 55
            assert self.configFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsError.targetClassName == "CustomFile"
            assert self.configFileTagsError.targetClassId == 12
            assert self.configFileTagsError.targetClassCode == 0x120
            assert self.configFileTagsError.targetFilePath == sourceFile.filePath
            assert self.configFileTagsError.targetFileName == sourceFile.fileName
            assert self.configFileTagsError.targetFileSize == sourceFile.fileSize
            assert self.configFileTagsError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTagsError.targetId == 55
            assert self.configFileTagsError.targetFileSize == sourceFile.fileSize

        self.configFileTagsError.lock()
        assert self.configFileTagsError.set_target_from_file(sourceFile) == False
        assert self.configFileTagsError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTagsError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTagsError.update({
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
        assert self.configFileTagsError.targetFilePath == "data/updated.toml"
        assert self.configFileTagsError.targetFileName == "updated.toml"
        assert self.configFileTagsError.targetFileSize == 88
        assert self.configFileTagsError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTagsError.targetId == 43
        assert self.configFileTagsError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileTagsError, attrName, new=badValue):
                assert self.configFileTagsError.check_attributes_conformity() == False
                assert self.configFileTagsError.to_dict() == {}
                assert str(self.configFileTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.configFileTagsError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileTagsError)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.configFileTagsError.to_dict()
        checksum = self.configFileTagsError.checksum

        assert self.configFileTagsError.update(False) == False
        assert self.configFileTagsError.update({"unknownOnly": 123}) == False
        assert self.configFileTagsError.from_dict(False) == False
        assert self.configFileTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(FileTagsError, 'from_dict', return_value=False):
            assert self.configFileTagsError.from_dict(data) == False

        with patch.object(FileTagsError, 'to_dict', return_value=False):
            assert self.configFileTagsError.to_dict() == {}

        assert self.configFileTagsError.checksum == checksum

        self.configFileTagsError.lock()
        checksum = self.configFileTagsError.checksum
        assert self.configFileTagsError.update({"targetFileSize": 999}) == False
        assert self.configFileTagsError.from_dict(data) == False
        assert self.configFileTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsError_identity",
            event="config file tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileTagsError_identity",
            description="instance of config file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all config file tags error of the core_identity",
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
                ConfigFileTagsError.__init_from_dict__(instance.to_dict()),
                ConfigFileTagsError.__init_from_json__(instance.to_json()),
                ConfigFileTagsError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTagsError, FileEvent)
        assert isinstance(self.configFileTagsError, FileError)
        assert isinstance(self.configFileTagsError, FileTagsError)
        assert isinstance(self.configFileTagsError, ConfigFileEvent)
        assert isinstance(self.configFileTagsError, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTagsError.set_target_from_file, self.configFileTagsError.set_target_from_instance):
            self.configFileTagsError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsError.targetFilePath == sourceFile.filePath
            assert self.configFileTagsError.targetConfigIsValid == True
            assert self.configFileTagsError.targetConfigFormat == "toml"
            assert self.configFileTagsError.targetConfigIsComplete == True

            checksum = self.configFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTagsError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTagsError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTagsError, attrName, newValue)
            assert getattr(self.configFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTagsError, attrName, badValue)

            assert getattr(self.configFileTagsError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTagsError, attrName)
            assert getattr(self.configFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.configFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.configFileTagsError.check_attributes_conformity() == False
            assert self.configFileTagsError.to_dict() == {}
            assert str(self.configFileTagsError) == "class not conform"

            setattr(self.configFileTagsError, f"_{attrName}", goodValue)
            assert self.configFileTagsError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTagsError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTagsError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTagsError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTagsError.to_dict()
        checksum = self.configFileTagsError.checksum

        assert self.configFileTagsError.update("not_a_dict") == False
        assert self.configFileTagsError.update({"unknownKey": 1}) == False
        assert self.configFileTagsError.from_dict("not_a_dict") == False
        assert self.configFileTagsError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTagsError.checksum == checksum

        with mock.patch.object(FileTagsError, "to_dict", return_value=False):
            assert self.configFileTagsError.to_dict() == {}
        with mock.patch.object(FileTagsError, "from_dict", return_value=False):
            assert self.configFileTagsError.from_dict(data) == False
        with mock.patch.object(FileTagsError, "check_attributes_conformity", return_value=False):
            assert self.configFileTagsError.check_attributes_conformity() == False

        self.configFileTagsError.lock()
        assert self.configFileTagsError.update({"targetConfigIsValid": False}) == False
        assert self.configFileTagsError.from_dict(data) == False