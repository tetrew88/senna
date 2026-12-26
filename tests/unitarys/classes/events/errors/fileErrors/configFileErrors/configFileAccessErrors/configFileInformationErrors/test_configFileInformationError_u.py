"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.configFileInformationError import *

class Test_configFileInformationError_u(unittest.TestCase):
    """
        testing class of the ConfigFileInformationError

            attribute:
                configFileInformationError: class to test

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
        self.configFileInformationError = ConfigFileInformationError(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="configFileInformationError",
            event="config file information",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileInformationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileInformationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInformationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileInformationError, ConfigFileInformationError)
        assert isinstance(self.configFileInformationError, FileAccessError)
        assert isinstance(self.configFileInformationError, ClassAccessError)
        assert isinstance(self.configFileInformationError, ClassAccessEvent)
        assert isinstance(self.configFileInformationError, ClassError)
        assert isinstance(self.configFileInformationError, ConfigFileError)
        assert isinstance(self.configFileInformationError, ConfigFileEvent)
        assert isinstance(self.configFileInformationError, ClassEvent)
        assert isinstance(self.configFileInformationError, Error)
        assert isinstance(self.configFileInformationError, Event)
        assert isinstance(self.configFileInformationError, MainClass)
        assert isinstance(self.configFileInformationError, Exception)

        assert self.configFileInformationError.id == 1
        assert self.configFileInformationError.accessorName == "testAccessor"
        assert self.configFileInformationError.accessType == "get"
        assert self.configFileInformationError.targetId == 42
        assert self.configFileInformationError.eventType == "configFileInformationError"
        assert self.configFileInformationError.event == "config file information"
        assert self.configFileInformationError.eventCode == 500
        assert self.configFileInformationError.classType == "ConfigFileInformationError"
        assert self.configFileInformationError.className == "ConfigFileInformationError"
        assert self.configFileInformationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileInformationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "config file information"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileInformationError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            ConfigFileInformationError(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileInformationError(accessType=123)
        with self.assertRaises(TypeError):
            ConfigFileInformationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileInformationError.to_dict()
        createdError = ConfigFileInformationError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInformationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileInformationError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileInformationError.to_json()
        createdError = ConfigFileInformationError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInformationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileInformationError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileInformationError.to_bytes()
        createdError = ConfigFileInformationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInformationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileInformationError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileInformationError.set_target_from_file, self.configFileInformationError.set_target_from_instance):
            self.configFileInformationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileInformationError.targetId == 55
            assert self.configFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.configFileInformationError.targetClassName == "CustomFile"
            assert self.configFileInformationError.targetClassId == 12
            assert self.configFileInformationError.targetClassCode == 0x120
            assert self.configFileInformationError.targetFilePath == sourceFile.filePath
            assert self.configFileInformationError.targetFileName == sourceFile.fileName
            assert self.configFileInformationError.targetFileSize == sourceFile.fileSize
            assert self.configFileInformationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileInformationError.targetId == 55
            assert self.configFileInformationError.targetFileSize == sourceFile.fileSize

        self.configFileInformationError.lock()
        assert self.configFileInformationError.set_target_from_file(sourceFile) == False
        assert self.configFileInformationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileInformationError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileInformationError.update({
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
        assert self.configFileInformationError.targetFilePath == "data/updated.toml"
        assert self.configFileInformationError.targetFileName == "updated.toml"
        assert self.configFileInformationError.targetFileSize == 88
        assert self.configFileInformationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileInformationError.targetId == 43
        assert self.configFileInformationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileInformationError(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="config file information_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInformationError_identity",
            description="instance of config file information error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInformationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file information error_identity",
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
                ConfigFileInformationError.__init_from_dict__(instance.to_dict()),
                ConfigFileInformationError.__init_from_json__(instance.to_json()),
                ConfigFileInformationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileInformationError, FileEvent)
        assert isinstance(self.configFileInformationError, FileError)
        assert isinstance(self.configFileInformationError, FileAccessError)
        assert isinstance(self.configFileInformationError, FileInformationError)
        assert isinstance(self.configFileInformationError, ConfigFileEvent)
        assert isinstance(self.configFileInformationError, ConfigFileError)
        assert isinstance(self.configFileInformationError, ConfigFileAccessError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileInformationError.set_target_from_file, self.configFileInformationError.set_target_from_instance):
            self.configFileInformationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.configFileInformationError.targetFilePath == sourceFile.filePath
            assert self.configFileInformationError.targetConfigIsValid == True
            assert self.configFileInformationError.targetConfigFormat == "toml"
            assert self.configFileInformationError.targetConfigIsComplete == True

            checksum = self.configFileInformationError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileInformationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileInformationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileInformationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileInformationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileInformationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileInformationError, attrName, newValue)
            assert getattr(self.configFileInformationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileInformationError, attrName, badValue)

            assert getattr(self.configFileInformationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileInformationError, attrName)
            assert getattr(self.configFileInformationError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileInformationError, f"_{attrName}", badValue)
            assert getattr(self.configFileInformationError, f"check_{attrName}_conformity")() == False
            assert self.configFileInformationError.check_attributes_conformity() == False
            assert self.configFileInformationError.to_dict() == {}
            assert str(self.configFileInformationError) == "class not conform"

            setattr(self.configFileInformationError, f"_{attrName}", goodValue)
            assert self.configFileInformationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileInformationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileInformationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileInformationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileInformationError.to_dict()
        checksum = self.configFileInformationError.checksum

        assert self.configFileInformationError.update("not_a_dict") == False
        assert self.configFileInformationError.update({"unknownKey": 1}) == False
        assert self.configFileInformationError.from_dict("not_a_dict") == False
        assert self.configFileInformationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileInformationError.checksum == checksum

        with mock.patch.object(FileInformationError, "to_dict", return_value=False):
            assert self.configFileInformationError.to_dict() == {}
        with mock.patch.object(FileInformationError, "from_dict", return_value=False):
            assert self.configFileInformationError.from_dict(data) == False
        with mock.patch.object(FileInformationError, "check_attributes_conformity", return_value=False):
            assert self.configFileInformationError.check_attributes_conformity() == False

        self.configFileInformationError.lock()
        assert self.configFileInformationError.update({"targetConfigIsValid": False}) == False
        assert self.configFileInformationError.from_dict(data) == False