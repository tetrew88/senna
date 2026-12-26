"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFile import *

class Test_failedUpdateConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFile

            attribute:
                failedUpdateConfigFile: class to test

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
        self.failedUpdateConfigFile = FailedUpdateConfigFile(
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
            event="failed update config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateConfigFile, FailedUpdateConfigFile)
        assert isinstance(self.failedUpdateConfigFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateConfigFile, ClassLifeCycleError)
        assert isinstance(self.failedUpdateConfigFile, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateConfigFile, ClassError)
        assert isinstance(self.failedUpdateConfigFile, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFile, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFile, ClassEvent)
        assert isinstance(self.failedUpdateConfigFile, Error)
        assert isinstance(self.failedUpdateConfigFile, Event)
        assert isinstance(self.failedUpdateConfigFile, MainClass)
        assert isinstance(self.failedUpdateConfigFile, Exception)

        assert self.failedUpdateConfigFile.id == 1
        assert self.failedUpdateConfigFile.targetId == 42
        assert self.failedUpdateConfigFile.eventType == "configFileLifeCycleError"
        assert self.failedUpdateConfigFile.event == "failed update config file"
        assert self.failedUpdateConfigFile.eventCode == 500
        assert self.failedUpdateConfigFile.classType == "FailedUpdateConfigFile"
        assert self.failedUpdateConfigFile.className == "FailedUpdateConfigFile"
        assert self.failedUpdateConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileLifeCycleError"
        assert defaultErr.event == "failed update config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateConfigFile):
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
            FailedUpdateConfigFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateConfigFile.to_dict()
        createdError = FailedUpdateConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateConfigFile.to_json()
        createdError = FailedUpdateConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateConfigFile.to_bytes()
        createdError = FailedUpdateConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateConfigFile.set_target_from_file, self.failedUpdateConfigFile.set_target_from_instance):
            self.failedUpdateConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFile.targetId == 55
            assert self.failedUpdateConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFile.targetClassName == "CustomFile"
            assert self.failedUpdateConfigFile.targetClassId == 12
            assert self.failedUpdateConfigFile.targetClassCode == 0x120
            assert self.failedUpdateConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFile.targetFileName == sourceFile.fileName
            assert self.failedUpdateConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateConfigFile.targetId == 55
            assert self.failedUpdateConfigFile.targetFileSize == sourceFile.fileSize

        self.failedUpdateConfigFile.lock()
        assert self.failedUpdateConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedUpdateConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateConfigFile.update({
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
        assert self.failedUpdateConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedUpdateConfigFile.targetFileName == "updated.toml"
        assert self.failedUpdateConfigFile.targetFileSize == 88
        assert self.failedUpdateConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateConfigFile.targetId == 43
        assert self.failedUpdateConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFile(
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
            event="failed update file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFile_identity",
            description="instance of failed update config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file error_identity",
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
                FailedUpdateConfigFile.__init_from_dict__(instance.to_dict()),
                FailedUpdateConfigFile.__init_from_json__(instance.to_json()),
                FailedUpdateConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateConfigFile, FileEvent)
        assert isinstance(self.failedUpdateConfigFile, FileError)
        assert isinstance(self.failedUpdateConfigFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateConfigFile, FailedUpdateFile)
        assert isinstance(self.failedUpdateConfigFile, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFile, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFile, ConfigFileLifeCycleError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateConfigFile.set_target_from_file, self.failedUpdateConfigFile.set_target_from_instance):
            self.failedUpdateConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFile.targetConfigIsValid == True
            assert self.failedUpdateConfigFile.targetConfigFormat == "toml"
            assert self.failedUpdateConfigFile.targetConfigIsComplete == True

            checksum = self.failedUpdateConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateConfigFile, attrName, newValue)
            assert getattr(self.failedUpdateConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateConfigFile, attrName, badValue)

            assert getattr(self.failedUpdateConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateConfigFile, attrName)
            assert getattr(self.failedUpdateConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateConfigFile.check_attributes_conformity() == False
            assert self.failedUpdateConfigFile.to_dict() == {}
            assert str(self.failedUpdateConfigFile) == "class not conform"

            setattr(self.failedUpdateConfigFile, f"_{attrName}", goodValue)
            assert self.failedUpdateConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateConfigFile.to_dict()
        checksum = self.failedUpdateConfigFile.checksum

        assert self.failedUpdateConfigFile.update("not_a_dict") == False
        assert self.failedUpdateConfigFile.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFile.from_dict("not_a_dict") == False
        assert self.failedUpdateConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFile.checksum == checksum

        with mock.patch.object(FailedUpdateFile, "to_dict", return_value=False):
            assert self.failedUpdateConfigFile.to_dict() == {}
        with mock.patch.object(FailedUpdateFile, "from_dict", return_value=False):
            assert self.failedUpdateConfigFile.from_dict(data) == False
        with mock.patch.object(FailedUpdateFile, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateConfigFile.check_attributes_conformity() == False

        self.failedUpdateConfigFile.lock()
        assert self.failedUpdateConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFile.from_dict(data) == False