"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessError import *

class Test_configFileAccessError_u(unittest.TestCase):
    """
        testing class of the ConfigFileAccessError

            attribute:
                configFileAccessError: class to test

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
        self.configFileAccessError = ConfigFileAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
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
            eventType="configFileAccessError",
            event="config file access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileAccessError, ConfigFileAccessError)
        assert isinstance(self.configFileAccessError, ClassAccessError)
        assert isinstance(self.configFileAccessError, ClassAccessEvent)
        assert isinstance(self.configFileAccessError, ClassError)
        assert isinstance(self.configFileAccessError, ConfigFileError)
        assert isinstance(self.configFileAccessError, ConfigFileEvent)
        assert isinstance(self.configFileAccessError, ClassEvent)
        assert isinstance(self.configFileAccessError, Error)
        assert isinstance(self.configFileAccessError, Event)
        assert isinstance(self.configFileAccessError, MainClass)
        assert isinstance(self.configFileAccessError, Exception)

        assert self.configFileAccessError.id == 1
        assert self.configFileAccessError.accessorName == "testAccessor"
        assert self.configFileAccessError.accessType == "inspect"
        assert self.configFileAccessError.targetId == 42
        assert self.configFileAccessError.eventType == "configFileAccessError"
        assert self.configFileAccessError.event == "config file access error"
        assert self.configFileAccessError.eventCode == 403
        assert self.configFileAccessError.classType == "ConfigFileAccessError"
        assert self.configFileAccessError.className == "ConfigFileAccessError"
        assert self.configFileAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileAccessError"
        assert defaultErr.event == "config file access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileAccessError):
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
            ConfigFileAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessError(accessType=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileAccessError.to_dict()
        createdError = ConfigFileAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileAccessError.to_json()
        createdError = ConfigFileAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileAccessError.to_bytes()
        createdError = ConfigFileAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileAccessError.set_target_from_file, self.configFileAccessError.set_target_from_instance):
            self.configFileAccessError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessError.targetId == 55
            assert self.configFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessError.targetClassName == "CustomFile"
            assert self.configFileAccessError.targetClassId == 12
            assert self.configFileAccessError.targetClassCode == 0x120
            assert self.configFileAccessError.targetFilePath == sourceFile.filePath
            assert self.configFileAccessError.targetFileName == sourceFile.fileName
            assert self.configFileAccessError.targetFileSize == sourceFile.fileSize
            assert self.configFileAccessError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileAccessError.targetId == 55
            assert self.configFileAccessError.targetFileSize == sourceFile.fileSize

        self.configFileAccessError.lock()
        assert self.configFileAccessError.set_target_from_file(sourceFile) == False
        assert self.configFileAccessError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileAccessError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileAccessError.update({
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
        assert self.configFileAccessError.targetFilePath == "data/updated.toml"
        assert self.configFileAccessError.targetFileName == "updated.toml"
        assert self.configFileAccessError.targetFileSize == 88
        assert self.configFileAccessError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileAccessError.targetId == 43
        assert self.configFileAccessError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileAccessError, attrName, new=badValue):
                assert self.configFileAccessError.check_attributes_conformity() == False
                assert self.configFileAccessError.to_dict() == {}
                assert str(self.configFileAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.configFileAccessError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileAccessError)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.configFileAccessError.to_dict()
        checksum = self.configFileAccessError.checksum

        assert self.configFileAccessError.update(False) == False
        assert self.configFileAccessError.update({"unknownOnly": 123}) == False
        assert self.configFileAccessError.from_dict(False) == False
        assert self.configFileAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(FileAccessError, 'from_dict', return_value=False):
            assert self.configFileAccessError.from_dict(data) == False

        with patch.object(FileAccessError, 'to_dict', return_value=False):
            assert self.configFileAccessError.to_dict() == {}

        assert self.configFileAccessError.checksum == checksum

        self.configFileAccessError.lock()
        checksum = self.configFileAccessError.checksum
        assert self.configFileAccessError.update({"targetFileSize": 999}) == False
        assert self.configFileAccessError.from_dict(data) == False
        assert self.configFileAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileAccessError(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessError_identity",
            event="config file access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAccessError_identity",
            description="instance of config file access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all config file access error of the core_identity",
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
                ConfigFileAccessError.__init_from_dict__(instance.to_dict()),
                ConfigFileAccessError.__init_from_json__(instance.to_json()),
                ConfigFileAccessError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileAccessError, FileEvent)
        assert isinstance(self.configFileAccessError, FileError)
        assert isinstance(self.configFileAccessError, FileAccessError)
        assert isinstance(self.configFileAccessError, ConfigFileEvent)
        assert isinstance(self.configFileAccessError, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileAccessError.set_target_from_file, self.configFileAccessError.set_target_from_instance):
            self.configFileAccessError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessError.targetFilePath == sourceFile.filePath
            assert self.configFileAccessError.targetConfigIsValid == True
            assert self.configFileAccessError.targetConfigFormat == "toml"
            assert self.configFileAccessError.targetConfigIsComplete == True

            checksum = self.configFileAccessError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileAccessError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileAccessError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileAccessError, attrName, newValue)
            assert getattr(self.configFileAccessError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileAccessError, attrName, badValue)

            assert getattr(self.configFileAccessError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileAccessError, attrName)
            assert getattr(self.configFileAccessError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileAccessError, f"_{attrName}", badValue)
            assert getattr(self.configFileAccessError, f"check_{attrName}_conformity")() == False
            assert self.configFileAccessError.check_attributes_conformity() == False
            assert self.configFileAccessError.to_dict() == {}
            assert str(self.configFileAccessError) == "class not conform"

            setattr(self.configFileAccessError, f"_{attrName}", goodValue)
            assert self.configFileAccessError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileAccessError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileAccessError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileAccessError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileAccessError.to_dict()
        checksum = self.configFileAccessError.checksum

        assert self.configFileAccessError.update("not_a_dict") == False
        assert self.configFileAccessError.update({"unknownKey": 1}) == False
        assert self.configFileAccessError.from_dict("not_a_dict") == False
        assert self.configFileAccessError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileAccessError.checksum == checksum

        with mock.patch.object(FileAccessError, "to_dict", return_value=False):
            assert self.configFileAccessError.to_dict() == {}
        with mock.patch.object(FileAccessError, "from_dict", return_value=False):
            assert self.configFileAccessError.from_dict(data) == False
        with mock.patch.object(FileAccessError, "check_attributes_conformity", return_value=False):
            assert self.configFileAccessError.check_attributes_conformity() == False

        self.configFileAccessError.lock()
        assert self.configFileAccessError.update({"targetConfigIsValid": False}) == False
        assert self.configFileAccessError.from_dict(data) == False