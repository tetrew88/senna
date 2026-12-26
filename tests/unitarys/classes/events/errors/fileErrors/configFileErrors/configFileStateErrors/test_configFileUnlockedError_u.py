"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileUnlockedError import *

class Test_configFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the ConfigFileUnlockedError

            attribute:
                configFileUnlockedError: class to test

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
        self.configFileUnlockedError = ConfigFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="configFileStateError",
            event="config file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileUnlockedError",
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
        assert isinstance(self.configFileUnlockedError, ConfigFileUnlockedError)
        assert isinstance(self.configFileUnlockedError, FileStateError)
        assert isinstance(self.configFileUnlockedError, ClassStateError)
        assert isinstance(self.configFileUnlockedError, ClassStateEvent)
        assert isinstance(self.configFileUnlockedError, ClassError)
        assert isinstance(self.configFileUnlockedError, ConfigFileError)
        assert isinstance(self.configFileUnlockedError, ConfigFileEvent)
        assert isinstance(self.configFileUnlockedError, ClassEvent)
        assert isinstance(self.configFileUnlockedError, Error)
        assert isinstance(self.configFileUnlockedError, Event)
        assert isinstance(self.configFileUnlockedError, MainClass)
        assert isinstance(self.configFileUnlockedError, Exception)

        assert self.configFileUnlockedError.id == 1
        assert self.configFileUnlockedError.stateName == "readOnly"
        assert self.configFileUnlockedError.oldState == "False"
        assert self.configFileUnlockedError.newState == "True"
        assert self.configFileUnlockedError.targetId == 42
        assert self.configFileUnlockedError.eventType == "configFileStateError"
        assert self.configFileUnlockedError.event == "config file unlocked error"
        assert self.configFileUnlockedError.eventCode == 409
        assert self.configFileUnlockedError.classType == "ConfigFileUnlockedError"
        assert self.configFileUnlockedError.className == "ConfigFileUnlockedError"
        assert self.configFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "config file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            ConfigFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileUnlockedError.to_dict()
        createdError = ConfigFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileUnlockedError.to_json()
        createdError = ConfigFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileUnlockedError.to_bytes()
        createdError = ConfigFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileUnlockedError.set_target_from_file, self.configFileUnlockedError.set_target_from_instance):
            self.configFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileUnlockedError.targetId == 55
            assert self.configFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.configFileUnlockedError.targetClassName == "CustomFile"
            assert self.configFileUnlockedError.targetClassId == 12
            assert self.configFileUnlockedError.targetClassCode == 0x120
            assert self.configFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.configFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.configFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.configFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileUnlockedError.targetId == 55
            assert self.configFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.configFileUnlockedError.lock()
        assert self.configFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.configFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileUnlockedError.update({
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
        assert self.configFileUnlockedError.targetFilePath == "data/updated.toml"
        assert self.configFileUnlockedError.targetFileName == "updated.toml"
        assert self.configFileUnlockedError.targetFileSize == 88
        assert self.configFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileUnlockedError.targetId == 43
        assert self.configFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="config file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of config file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file unlocked error_identity",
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
                ConfigFileUnlockedError.__init_from_dict__(instance.to_dict()),
                ConfigFileUnlockedError.__init_from_json__(instance.to_json()),
                ConfigFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileUnlockedError, FileEvent)
        assert isinstance(self.configFileUnlockedError, FileError)
        assert isinstance(self.configFileUnlockedError, FileStateError)
        assert isinstance(self.configFileUnlockedError, FileUnlockedError)
        assert isinstance(self.configFileUnlockedError, ConfigFileEvent)
        assert isinstance(self.configFileUnlockedError, ConfigFileError)
        assert isinstance(self.configFileUnlockedError, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileUnlockedError.set_target_from_file, self.configFileUnlockedError.set_target_from_instance):
            self.configFileUnlockedError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.configFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.configFileUnlockedError.targetConfigIsValid == True
            assert self.configFileUnlockedError.targetConfigFormat == "toml"
            assert self.configFileUnlockedError.targetConfigIsComplete == True

            checksum = self.configFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileUnlockedError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileUnlockedError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlockedError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileUnlockedError, attrName, newValue)
            assert getattr(self.configFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileUnlockedError, attrName, badValue)

            assert getattr(self.configFileUnlockedError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileUnlockedError, attrName)
            assert getattr(self.configFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.configFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.configFileUnlockedError.check_attributes_conformity() == False
            assert self.configFileUnlockedError.to_dict() == {}
            assert str(self.configFileUnlockedError) == "class not conform"

            setattr(self.configFileUnlockedError, f"_{attrName}", goodValue)
            assert self.configFileUnlockedError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileUnlockedError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileUnlockedError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileUnlockedError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileUnlockedError.to_dict()
        checksum = self.configFileUnlockedError.checksum

        assert self.configFileUnlockedError.update("not_a_dict") == False
        assert self.configFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.configFileUnlockedError.from_dict("not_a_dict") == False
        assert self.configFileUnlockedError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileUnlockedError.checksum == checksum

        with mock.patch.object(FileUnlockedError, "to_dict", return_value=False):
            assert self.configFileUnlockedError.to_dict() == {}
        with mock.patch.object(FileUnlockedError, "from_dict", return_value=False):
            assert self.configFileUnlockedError.from_dict(data) == False
        with mock.patch.object(FileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.configFileUnlockedError.check_attributes_conformity() == False

        self.configFileUnlockedError.lock()
        assert self.configFileUnlockedError.update({"targetConfigIsValid": False}) == False
        assert self.configFileUnlockedError.from_dict(data) == False