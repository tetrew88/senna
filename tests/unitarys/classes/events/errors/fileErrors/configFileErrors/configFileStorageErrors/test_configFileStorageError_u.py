"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.configFileStorageError import *

class Test_configFileStorageError_u(unittest.TestCase):
    """
        testing class of the ConfigFileStorageError

            attribute:
                configFileStorageError: class to test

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
        self.configFileStorageError = ConfigFileStorageError(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            eventType="configFileStorageError",
            event="config file storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileStorageError, ConfigFileStorageError)
        assert isinstance(self.configFileStorageError, ClassStorageError)
        assert isinstance(self.configFileStorageError, ClassStorageEvent)
        assert isinstance(self.configFileStorageError, ClassError)
        assert isinstance(self.configFileStorageError, ConfigFileError)
        assert isinstance(self.configFileStorageError, ConfigFileEvent)
        assert isinstance(self.configFileStorageError, ClassEvent)
        assert isinstance(self.configFileStorageError, Error)
        assert isinstance(self.configFileStorageError, Event)
        assert isinstance(self.configFileStorageError, MainClass)
        assert isinstance(self.configFileStorageError, Exception)

        assert self.configFileStorageError.id == 1
        assert self.configFileStorageError.storageName == "local_sqlite"
        assert self.configFileStorageError.storageAction == "save"
        assert self.configFileStorageError.targetId == 42
        assert self.configFileStorageError.eventType == "configFileStorageError"
        assert self.configFileStorageError.event == "config file storage error"
        assert self.configFileStorageError.eventCode == 500
        assert self.configFileStorageError.classType == "ConfigFileStorageError"
        assert self.configFileStorageError.className == "ConfigFileStorageError"
        assert self.configFileStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStorageError"
        assert defaultErr.event == "config file storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            ConfigFileStorageError(storageName=123)
        with self.assertRaises(TypeError):
            ConfigFileStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileStorageError.to_dict()
        createdError = ConfigFileStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileStorageError.to_json()
        createdError = ConfigFileStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileStorageError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileStorageError.to_bytes()
        createdError = ConfigFileStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileStorageError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileStorageError.set_target_from_file, self.configFileStorageError.set_target_from_instance):
            self.configFileStorageError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileStorageError.targetId == 55
            assert self.configFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.configFileStorageError.targetClassName == "CustomFile"
            assert self.configFileStorageError.targetClassId == 12
            assert self.configFileStorageError.targetClassCode == 0x120
            assert self.configFileStorageError.targetFilePath == sourceFile.filePath
            assert self.configFileStorageError.targetFileName == sourceFile.fileName
            assert self.configFileStorageError.targetFileSize == sourceFile.fileSize
            assert self.configFileStorageError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileStorageError.targetId == 55
            assert self.configFileStorageError.targetFileSize == sourceFile.fileSize

        self.configFileStorageError.lock()
        assert self.configFileStorageError.set_target_from_file(sourceFile) == False
        assert self.configFileStorageError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileStorageError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileStorageError.update({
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
        assert self.configFileStorageError.targetFilePath == "data/updated.toml"
        assert self.configFileStorageError.targetFileName == "updated.toml"
        assert self.configFileStorageError.targetFileSize == 88
        assert self.configFileStorageError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileStorageError.targetId == 43
        assert self.configFileStorageError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileStorageError, attrName, new=badValue):
                assert self.configFileStorageError.check_attributes_conformity() == False
                assert self.configFileStorageError.to_dict() == {}
                assert str(self.configFileStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.configFileStorageError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileStorageError)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.configFileStorageError.to_dict()
        checksum = self.configFileStorageError.checksum

        assert self.configFileStorageError.update(False) == False
        assert self.configFileStorageError.update({"unknownOnly": 123}) == False
        assert self.configFileStorageError.from_dict(False) == False
        assert self.configFileStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(FileStorageError, 'from_dict', return_value=False):
            assert self.configFileStorageError.from_dict(data) == False

        with patch.object(FileStorageError, 'to_dict', return_value=False):
            assert self.configFileStorageError.to_dict() == {}

        assert self.configFileStorageError.checksum == checksum

        self.configFileStorageError.lock()
        checksum = self.configFileStorageError.checksum
        assert self.configFileStorageError.update({"targetFileSize": 999}) == False
        assert self.configFileStorageError.from_dict(data) == False
        assert self.configFileStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            eventType="fileStorageError_identity",
            event="config file storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileStorageError_identity",
            description="instance of config file storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all config file storage error of the core_identity",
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
                ConfigFileStorageError.__init_from_dict__(instance.to_dict()),
                ConfigFileStorageError.__init_from_json__(instance.to_json()),
                ConfigFileStorageError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileStorageError, FileEvent)
        assert isinstance(self.configFileStorageError, FileError)
        assert isinstance(self.configFileStorageError, FileStorageError)
        assert isinstance(self.configFileStorageError, ConfigFileEvent)
        assert isinstance(self.configFileStorageError, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileStorageError.set_target_from_file, self.configFileStorageError.set_target_from_instance):
            self.configFileStorageError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.configFileStorageError.targetFilePath == sourceFile.filePath
            assert self.configFileStorageError.targetConfigIsValid == True
            assert self.configFileStorageError.targetConfigFormat == "toml"
            assert self.configFileStorageError.targetConfigIsComplete == True

            checksum = self.configFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileStorageError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileStorageError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileStorageError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileStorageError, attrName, newValue)
            assert getattr(self.configFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileStorageError, attrName, badValue)

            assert getattr(self.configFileStorageError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileStorageError, attrName)
            assert getattr(self.configFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.configFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.configFileStorageError.check_attributes_conformity() == False
            assert self.configFileStorageError.to_dict() == {}
            assert str(self.configFileStorageError) == "class not conform"

            setattr(self.configFileStorageError, f"_{attrName}", goodValue)
            assert self.configFileStorageError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileStorageError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileStorageError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileStorageError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileStorageError.to_dict()
        checksum = self.configFileStorageError.checksum

        assert self.configFileStorageError.update("not_a_dict") == False
        assert self.configFileStorageError.update({"unknownKey": 1}) == False
        assert self.configFileStorageError.from_dict("not_a_dict") == False
        assert self.configFileStorageError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileStorageError.checksum == checksum

        with mock.patch.object(FileStorageError, "to_dict", return_value=False):
            assert self.configFileStorageError.to_dict() == {}
        with mock.patch.object(FileStorageError, "from_dict", return_value=False):
            assert self.configFileStorageError.from_dict(data) == False
        with mock.patch.object(FileStorageError, "check_attributes_conformity", return_value=False):
            assert self.configFileStorageError.check_attributes_conformity() == False

        self.configFileStorageError.lock()
        assert self.configFileStorageError.update({"targetConfigIsValid": False}) == False
        assert self.configFileStorageError.from_dict(data) == False