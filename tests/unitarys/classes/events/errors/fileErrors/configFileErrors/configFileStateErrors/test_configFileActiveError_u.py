"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileActiveError import *

class Test_configFileActiveError_u(unittest.TestCase):
    """
        testing class of the ConfigFileActiveError

            attribute:
                configFileActiveError: class to test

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
        self.configFileActiveError = ConfigFileActiveError(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            event="config file active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileActiveError",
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
        assert isinstance(self.configFileActiveError, ConfigFileActiveError)
        assert isinstance(self.configFileActiveError, FileStateError)
        assert isinstance(self.configFileActiveError, ClassStateError)
        assert isinstance(self.configFileActiveError, ClassStateEvent)
        assert isinstance(self.configFileActiveError, ClassError)
        assert isinstance(self.configFileActiveError, ConfigFileError)
        assert isinstance(self.configFileActiveError, ConfigFileEvent)
        assert isinstance(self.configFileActiveError, ClassEvent)
        assert isinstance(self.configFileActiveError, Error)
        assert isinstance(self.configFileActiveError, Event)
        assert isinstance(self.configFileActiveError, MainClass)
        assert isinstance(self.configFileActiveError, Exception)

        assert self.configFileActiveError.id == 1
        assert self.configFileActiveError.stateName == "isActive"
        assert self.configFileActiveError.oldState == "True"
        assert self.configFileActiveError.newState == "False"
        assert self.configFileActiveError.targetId == 42
        assert self.configFileActiveError.eventType == "configFileStateError"
        assert self.configFileActiveError.event == "config file active error"
        assert self.configFileActiveError.eventCode == 409
        assert self.configFileActiveError.classType == "ConfigFileActiveError"
        assert self.configFileActiveError.className == "ConfigFileActiveError"
        assert self.configFileActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "config file active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileActiveError):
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
            ConfigFileActiveError(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileActiveError(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileActiveError(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileActiveError.to_dict()
        createdError = ConfigFileActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileActiveError.to_json()
        createdError = ConfigFileActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileActiveError.to_bytes()
        createdError = ConfigFileActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileActiveError.set_target_from_file, self.configFileActiveError.set_target_from_instance):
            self.configFileActiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileActiveError.targetId == 55
            assert self.configFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.configFileActiveError.targetClassName == "CustomFile"
            assert self.configFileActiveError.targetClassId == 12
            assert self.configFileActiveError.targetClassCode == 0x120
            assert self.configFileActiveError.targetFilePath == sourceFile.filePath
            assert self.configFileActiveError.targetFileName == sourceFile.fileName
            assert self.configFileActiveError.targetFileSize == sourceFile.fileSize
            assert self.configFileActiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileActiveError.targetId == 55
            assert self.configFileActiveError.targetFileSize == sourceFile.fileSize

        self.configFileActiveError.lock()
        assert self.configFileActiveError.set_target_from_file(sourceFile) == False
        assert self.configFileActiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileActiveError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileActiveError.update({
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
        assert self.configFileActiveError.targetFilePath == "data/updated.toml"
        assert self.configFileActiveError.targetFileName == "updated.toml"
        assert self.configFileActiveError.targetFileSize == 88
        assert self.configFileActiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileActiveError.targetId == 43
        assert self.configFileActiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileActiveError(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="config file active error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileActiveError_identity",
            description="instance of config file active error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file active error_identity",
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
                ConfigFileActiveError.__init_from_dict__(instance.to_dict()),
                ConfigFileActiveError.__init_from_json__(instance.to_json()),
                ConfigFileActiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileActiveError, FileEvent)
        assert isinstance(self.configFileActiveError, FileError)
        assert isinstance(self.configFileActiveError, FileStateError)
        assert isinstance(self.configFileActiveError, FileActiveError)
        assert isinstance(self.configFileActiveError, ConfigFileEvent)
        assert isinstance(self.configFileActiveError, ConfigFileError)
        assert isinstance(self.configFileActiveError, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileActiveError.set_target_from_file, self.configFileActiveError.set_target_from_instance):
            self.configFileActiveError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.configFileActiveError.targetFilePath == sourceFile.filePath
            assert self.configFileActiveError.targetConfigIsValid == True
            assert self.configFileActiveError.targetConfigFormat == "toml"
            assert self.configFileActiveError.targetConfigIsComplete == True

            checksum = self.configFileActiveError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileActiveError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileActiveError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileActiveError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileActiveError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileActiveError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileActiveError, attrName, newValue)
            assert getattr(self.configFileActiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileActiveError, attrName, badValue)

            assert getattr(self.configFileActiveError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileActiveError, attrName)
            assert getattr(self.configFileActiveError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileActiveError, f"_{attrName}", badValue)
            assert getattr(self.configFileActiveError, f"check_{attrName}_conformity")() == False
            assert self.configFileActiveError.check_attributes_conformity() == False
            assert self.configFileActiveError.to_dict() == {}
            assert str(self.configFileActiveError) == "class not conform"

            setattr(self.configFileActiveError, f"_{attrName}", goodValue)
            assert self.configFileActiveError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileActiveError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileActiveError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileActiveError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileActiveError.to_dict()
        checksum = self.configFileActiveError.checksum

        assert self.configFileActiveError.update("not_a_dict") == False
        assert self.configFileActiveError.update({"unknownKey": 1}) == False
        assert self.configFileActiveError.from_dict("not_a_dict") == False
        assert self.configFileActiveError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileActiveError.checksum == checksum

        with mock.patch.object(FileActiveError, "to_dict", return_value=False):
            assert self.configFileActiveError.to_dict() == {}
        with mock.patch.object(FileActiveError, "from_dict", return_value=False):
            assert self.configFileActiveError.from_dict(data) == False
        with mock.patch.object(FileActiveError, "check_attributes_conformity", return_value=False):
            assert self.configFileActiveError.check_attributes_conformity() == False

        self.configFileActiveError.lock()
        assert self.configFileActiveError.update({"targetConfigIsValid": False}) == False
        assert self.configFileActiveError.from_dict(data) == False