"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedWriteConfigFile import *

class Test_failedWriteConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedWriteConfigFile

            attribute:
                failedWriteConfigFile: class to test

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
        self.failedWriteConfigFile = FailedWriteConfigFile(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileWriteError",
            event="failed write config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedWriteConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedWriteConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedWriteConfigFile, FailedWriteConfigFile)
        assert isinstance(self.failedWriteConfigFile, FileWriteError)
        assert isinstance(self.failedWriteConfigFile, FileWriteEvent)
        assert isinstance(self.failedWriteConfigFile, FileOperationError)
        assert isinstance(self.failedWriteConfigFile, FileOperationEvent)
        assert isinstance(self.failedWriteConfigFile, ConfigFileError)
        assert isinstance(self.failedWriteConfigFile, ConfigFileEvent)
        assert isinstance(self.failedWriteConfigFile, ClassError)
        assert isinstance(self.failedWriteConfigFile, ClassEvent)
        assert isinstance(self.failedWriteConfigFile, Error)
        assert isinstance(self.failedWriteConfigFile, Event)
        assert isinstance(self.failedWriteConfigFile, MainClass)
        assert isinstance(self.failedWriteConfigFile, Exception)

        assert self.failedWriteConfigFile.id == 1
        assert self.failedWriteConfigFile.targetFilePath == "data/report.toml"
        assert self.failedWriteConfigFile.fileAction == "write"
        assert self.failedWriteConfigFile.targetId == 42
        assert self.failedWriteConfigFile.eventType == "configFileWriteError"
        assert self.failedWriteConfigFile.event == "failed write config file"
        assert self.failedWriteConfigFile.eventCode == 500
        assert self.failedWriteConfigFile.classType == "FailedWriteConfigFile"
        assert self.failedWriteConfigFile.className == "FailedWriteConfigFile"
        assert self.failedWriteConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedWriteConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileWriteError"
        assert defaultErr.event == "failed write config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedWriteConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedWriteConfigFile):
            raise defaultErr
        with self.assertRaises(FileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedWriteConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedWriteConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedWriteConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedWriteConfigFile.to_dict()
        createdError = FailedWriteConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedWriteConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedWriteConfigFile.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedWriteConfigFile.to_json()
        createdError = FailedWriteConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedWriteConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedWriteConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedWriteConfigFile.to_bytes()
        createdError = FailedWriteConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedWriteConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedWriteConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedWriteConfigFile.set_target_from_file, self.failedWriteConfigFile.set_target_from_instance):
            self.failedWriteConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedWriteConfigFile.targetId == 55
            assert self.failedWriteConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteConfigFile.targetClassName == "CustomFile"
            assert self.failedWriteConfigFile.targetClassId == 12
            assert self.failedWriteConfigFile.targetClassCode == 0x120
            assert self.failedWriteConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedWriteConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteConfigFile.targetFileName == sourceFile.fileName
            assert self.failedWriteConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedWriteConfigFile.lock()
        assert self.failedWriteConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedWriteConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedWriteConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedWriteConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedWriteConfigFile.update({
            "targetFileSize": 88,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedWriteConfigFile.targetFileSize == 88
        assert self.failedWriteConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedWriteConfigFile.targetFileName == "updated.toml"
        assert self.failedWriteConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedWriteConfigFile.targetId == 43
        assert self.failedWriteConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedWriteConfigFile(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of failed write config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed write config file error_identity",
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
                FailedWriteConfigFile.__init_from_dict__(instance.to_dict()),
                FailedWriteConfigFile.__init_from_json__(instance.to_json()),
                FailedWriteConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedWriteConfigFile, FileEvent)
        assert isinstance(self.failedWriteConfigFile, FileError)
        assert isinstance(self.failedWriteConfigFile, FileOperationEvent)
        assert isinstance(self.failedWriteConfigFile, FileOperationError)
        assert isinstance(self.failedWriteConfigFile, FileWriteEvent)
        assert isinstance(self.failedWriteConfigFile, FileWriteError)
        assert isinstance(self.failedWriteConfigFile, FailedWriteFile)
        assert isinstance(self.failedWriteConfigFile, ConfigFileEvent)
        assert isinstance(self.failedWriteConfigFile, ConfigFileError)
        assert isinstance(self.failedWriteConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedWriteConfigFile, ConfigFileWriteError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedWriteConfigFile.set_target_from_file, self.failedWriteConfigFile.set_target_from_instance):
            self.failedWriteConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedWriteConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteConfigFile.targetConfigIsValid == True
            assert self.failedWriteConfigFile.targetConfigFormat == "toml"
            assert self.failedWriteConfigFile.targetConfigIsComplete == True

            checksum = self.failedWriteConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedWriteConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedWriteConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedWriteConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedWriteConfigFile, attrName, newValue)
            assert getattr(self.failedWriteConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteConfigFile, attrName, badValue)

            assert getattr(self.failedWriteConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedWriteConfigFile, attrName)
            assert getattr(self.failedWriteConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteConfigFile.check_attributes_conformity() == False
            assert self.failedWriteConfigFile.to_dict() == {}
            assert str(self.failedWriteConfigFile) == "class not conform"

            setattr(self.failedWriteConfigFile, f"_{attrName}", goodValue)
            assert self.failedWriteConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedWriteConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedWriteConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedWriteConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedWriteConfigFile.to_dict()
        checksum = self.failedWriteConfigFile.checksum

        assert self.failedWriteConfigFile.update("not_a_dict") == False
        assert self.failedWriteConfigFile.update({"unknownKey": 1}) == False
        assert self.failedWriteConfigFile.from_dict("not_a_dict") == False
        assert self.failedWriteConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedWriteConfigFile.checksum == checksum

        with mock.patch.object(FailedWriteFile, "to_dict", return_value=False):
            assert self.failedWriteConfigFile.to_dict() == {}
        with mock.patch.object(FailedWriteFile, "from_dict", return_value=False):
            assert self.failedWriteConfigFile.from_dict(data) == False
        with mock.patch.object(FailedWriteFile, "check_attributes_conformity", return_value=False):
            assert self.failedWriteConfigFile.check_attributes_conformity() == False

        self.failedWriteConfigFile.lock()
        assert self.failedWriteConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedWriteConfigFile.from_dict(data) == False