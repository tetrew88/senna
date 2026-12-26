"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedRegisterConfigFile import *

class Test_failedRegisterConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedRegisterConfigFile

            attribute:
                failedRegisterConfigFile: class to test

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
        self.failedRegisterConfigFile = FailedRegisterConfigFile(
            id=1,
            storageName="core_registry",
            storageAction="register",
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
            event="failed register config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterConfigFile, FailedRegisterConfigFile)
        assert isinstance(self.failedRegisterConfigFile, FileStorageError)
        assert isinstance(self.failedRegisterConfigFile, ClassStorageError)
        assert isinstance(self.failedRegisterConfigFile, ClassStorageEvent)
        assert isinstance(self.failedRegisterConfigFile, ClassError)
        assert isinstance(self.failedRegisterConfigFile, ConfigFileError)
        assert isinstance(self.failedRegisterConfigFile, ConfigFileEvent)
        assert isinstance(self.failedRegisterConfigFile, ClassEvent)
        assert isinstance(self.failedRegisterConfigFile, Error)
        assert isinstance(self.failedRegisterConfigFile, Event)
        assert isinstance(self.failedRegisterConfigFile, MainClass)
        assert isinstance(self.failedRegisterConfigFile, Exception)

        assert self.failedRegisterConfigFile.id == 1
        assert self.failedRegisterConfigFile.storageName == "core_registry"
        assert self.failedRegisterConfigFile.storageAction == "register"
        assert self.failedRegisterConfigFile.targetId == 42
        assert self.failedRegisterConfigFile.eventType == "configFileStorageError"
        assert self.failedRegisterConfigFile.event == "failed register config file"
        assert self.failedRegisterConfigFile.eventCode == 500
        assert self.failedRegisterConfigFile.classType == "FailedRegisterConfigFile"
        assert self.failedRegisterConfigFile.className == "FailedRegisterConfigFile"
        assert self.failedRegisterConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStorageError"
        assert defaultErr.event == "failed register config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterConfigFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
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
            FailedRegisterConfigFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterConfigFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterConfigFile.to_dict()
        createdError = FailedRegisterConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterConfigFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterConfigFile.to_json()
        createdError = FailedRegisterConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterConfigFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterConfigFile.to_bytes()
        createdError = FailedRegisterConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "configFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterConfigFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRegisterConfigFile.set_target_from_file, self.failedRegisterConfigFile.set_target_from_instance):
            self.failedRegisterConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterConfigFile.targetId == 55
            assert self.failedRegisterConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterConfigFile.targetClassName == "CustomFile"
            assert self.failedRegisterConfigFile.targetClassId == 12
            assert self.failedRegisterConfigFile.targetClassCode == 0x120
            assert self.failedRegisterConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterConfigFile.targetFileName == sourceFile.fileName
            assert self.failedRegisterConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedRegisterConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRegisterConfigFile.targetId == 55
            assert self.failedRegisterConfigFile.targetFileSize == sourceFile.fileSize

        self.failedRegisterConfigFile.lock()
        assert self.failedRegisterConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedRegisterConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRegisterConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRegisterConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRegisterConfigFile.update({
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
        assert self.failedRegisterConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedRegisterConfigFile.targetFileName == "updated.toml"
        assert self.failedRegisterConfigFile.targetFileSize == 88
        assert self.failedRegisterConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRegisterConfigFile.targetId == 43
        assert self.failedRegisterConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRegisterConfigFile(
            storageName="_identity",
            storageAction="register_identity",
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
            event="failed register file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRegisterFile_identity",
            description="instance of failed register config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRegisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed register config file error_identity",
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
                FailedRegisterConfigFile.__init_from_dict__(instance.to_dict()),
                FailedRegisterConfigFile.__init_from_json__(instance.to_json()),
                FailedRegisterConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRegisterConfigFile, FileEvent)
        assert isinstance(self.failedRegisterConfigFile, FileError)
        assert isinstance(self.failedRegisterConfigFile, FileStorageError)
        assert isinstance(self.failedRegisterConfigFile, FailedRegisterFile)
        assert isinstance(self.failedRegisterConfigFile, ConfigFileEvent)
        assert isinstance(self.failedRegisterConfigFile, ConfigFileError)
        assert isinstance(self.failedRegisterConfigFile, ConfigFileStorageError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRegisterConfigFile.set_target_from_file, self.failedRegisterConfigFile.set_target_from_instance):
            self.failedRegisterConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterConfigFile.targetConfigIsValid == True
            assert self.failedRegisterConfigFile.targetConfigFormat == "toml"
            assert self.failedRegisterConfigFile.targetConfigIsComplete == True

            checksum = self.failedRegisterConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRegisterConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedRegisterConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedRegisterConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRegisterConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedRegisterConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedRegisterConfigFile, attrName, newValue)
            assert getattr(self.failedRegisterConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterConfigFile, attrName, badValue)

            assert getattr(self.failedRegisterConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRegisterConfigFile, attrName)
            assert getattr(self.failedRegisterConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRegisterConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedRegisterConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedRegisterConfigFile.check_attributes_conformity() == False
            assert self.failedRegisterConfigFile.to_dict() == {}
            assert str(self.failedRegisterConfigFile) == "class not conform"

            setattr(self.failedRegisterConfigFile, f"_{attrName}", goodValue)
            assert self.failedRegisterConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedRegisterConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedRegisterConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedRegisterConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRegisterConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedRegisterConfigFile.to_dict()
        checksum = self.failedRegisterConfigFile.checksum

        assert self.failedRegisterConfigFile.update("not_a_dict") == False
        assert self.failedRegisterConfigFile.update({"unknownKey": 1}) == False
        assert self.failedRegisterConfigFile.from_dict("not_a_dict") == False
        assert self.failedRegisterConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedRegisterConfigFile.checksum == checksum

        with mock.patch.object(FailedRegisterFile, "to_dict", return_value=False):
            assert self.failedRegisterConfigFile.to_dict() == {}
        with mock.patch.object(FailedRegisterFile, "from_dict", return_value=False):
            assert self.failedRegisterConfigFile.from_dict(data) == False
        with mock.patch.object(FailedRegisterFile, "check_attributes_conformity", return_value=False):
            assert self.failedRegisterConfigFile.check_attributes_conformity() == False

        self.failedRegisterConfigFile.lock()
        assert self.failedRegisterConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedRegisterConfigFile.from_dict(data) == False