"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCloneConfigFile import *

class Test_failedCloneConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedCloneConfigFile

            attribute:
                failedCloneConfigFile: class to test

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
        self.failedCloneConfigFile = FailedCloneConfigFile(
            id=1,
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
            eventType="configFileLifeCycleError",
            event="failed clone config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCloneConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCloneConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCloneFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCloneConfigFile, FailedCloneConfigFile)
        assert isinstance(self.failedCloneConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCloneConfigFile, ClassLifeCycleError)
        assert isinstance(self.failedCloneConfigFile, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneConfigFile, ClassError)
        assert isinstance(self.failedCloneConfigFile, ConfigFileError)
        assert isinstance(self.failedCloneConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCloneConfigFile, ClassEvent)
        assert isinstance(self.failedCloneConfigFile, Error)
        assert isinstance(self.failedCloneConfigFile, Event)
        assert isinstance(self.failedCloneConfigFile, MainClass)
        assert isinstance(self.failedCloneConfigFile, Exception)

        assert self.failedCloneConfigFile.id == 1
        assert self.failedCloneConfigFile.targetId == 42
        assert self.failedCloneConfigFile.eventType == "configFileLifeCycleError"
        assert self.failedCloneConfigFile.event == "failed clone config file"
        assert self.failedCloneConfigFile.eventCode == 500
        assert self.failedCloneConfigFile.classType == "FailedCloneConfigFile"
        assert self.failedCloneConfigFile.className == "FailedCloneConfigFile"
        assert self.failedCloneConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCloneConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileLifeCycleError"
        assert defaultErr.event == "failed clone config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCloneConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCloneConfigFile):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedCloneConfigFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneConfigFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCloneConfigFile.to_dict()
        createdError = FailedCloneConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCloneConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneConfigFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCloneConfigFile.to_json()
        createdError = FailedCloneConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCloneConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneConfigFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCloneConfigFile.to_bytes()
        createdError = FailedCloneConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCloneConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneConfigFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCloneConfigFile.set_target_from_file, self.failedCloneConfigFile.set_target_from_instance):
            self.failedCloneConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCloneConfigFile.targetId == 55
            assert self.failedCloneConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneConfigFile.targetClassName == "CustomFile"
            assert self.failedCloneConfigFile.targetClassId == 12
            assert self.failedCloneConfigFile.targetClassCode == 0x120
            assert self.failedCloneConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneConfigFile.targetFileName == sourceFile.fileName
            assert self.failedCloneConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedCloneConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCloneConfigFile.targetId == 55
            assert self.failedCloneConfigFile.targetFileSize == sourceFile.fileSize

        self.failedCloneConfigFile.lock()
        assert self.failedCloneConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedCloneConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCloneConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCloneConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCloneConfigFile.update({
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
        assert self.failedCloneConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedCloneConfigFile.targetFileName == "updated.toml"
        assert self.failedCloneConfigFile.targetFileSize == 88
        assert self.failedCloneConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCloneConfigFile.targetId == 43
        assert self.failedCloneConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCloneConfigFile(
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
            eventType="fileLifeCycleError_identity",
            event="failed clone file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCloneFile_identity",
            description="instance of failed clone config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCloneFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed clone config file error_identity",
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
                FailedCloneConfigFile.__init_from_dict__(instance.to_dict()),
                FailedCloneConfigFile.__init_from_json__(instance.to_json()),
                FailedCloneConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCloneConfigFile, FileEvent)
        assert isinstance(self.failedCloneConfigFile, FileError)
        assert isinstance(self.failedCloneConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCloneConfigFile, FailedCloneFile)
        assert isinstance(self.failedCloneConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCloneConfigFile, ConfigFileError)
        assert isinstance(self.failedCloneConfigFile, ConfigFileLifeCycleError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCloneConfigFile.set_target_from_file, self.failedCloneConfigFile.set_target_from_instance):
            self.failedCloneConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCloneConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneConfigFile.targetConfigIsValid == True
            assert self.failedCloneConfigFile.targetConfigFormat == "toml"
            assert self.failedCloneConfigFile.targetConfigIsComplete == True

            checksum = self.failedCloneConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCloneConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCloneConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCloneConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCloneConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCloneConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCloneConfigFile, attrName, newValue)
            assert getattr(self.failedCloneConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneConfigFile, attrName, badValue)

            assert getattr(self.failedCloneConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCloneConfigFile, attrName)
            assert getattr(self.failedCloneConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCloneConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCloneConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCloneConfigFile.check_attributes_conformity() == False
            assert self.failedCloneConfigFile.to_dict() == {}
            assert str(self.failedCloneConfigFile) == "class not conform"

            setattr(self.failedCloneConfigFile, f"_{attrName}", goodValue)
            assert self.failedCloneConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCloneConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCloneConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCloneConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCloneConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCloneConfigFile.to_dict()
        checksum = self.failedCloneConfigFile.checksum

        assert self.failedCloneConfigFile.update("not_a_dict") == False
        assert self.failedCloneConfigFile.update({"unknownKey": 1}) == False
        assert self.failedCloneConfigFile.from_dict("not_a_dict") == False
        assert self.failedCloneConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCloneConfigFile.checksum == checksum

        with mock.patch.object(FailedCloneFile, "to_dict", return_value=False):
            assert self.failedCloneConfigFile.to_dict() == {}
        with mock.patch.object(FailedCloneFile, "from_dict", return_value=False):
            assert self.failedCloneConfigFile.from_dict(data) == False
        with mock.patch.object(FailedCloneFile, "check_attributes_conformity", return_value=False):
            assert self.failedCloneConfigFile.check_attributes_conformity() == False

        self.failedCloneConfigFile.lock()
        assert self.failedCloneConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedCloneConfigFile.from_dict(data) == False