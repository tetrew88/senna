"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedUpdateConfigFileContent import *

class Test_failedUpdateConfigFileContent_u(unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileContent

            attribute:
                failedUpdateConfigFileContent: class to test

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
        self.failedUpdateConfigFileContent = FailedUpdateConfigFileContent(
            id=1,
            modifiedKeys=["name", "level"],
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="update",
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
            event="failed update config file content",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateConfigFileContent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateConfigFileContent",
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
        assert isinstance(self.failedUpdateConfigFileContent, FailedUpdateConfigFileContent)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileWriteError)
        assert isinstance(self.failedUpdateConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileContent, ClassError)
        assert isinstance(self.failedUpdateConfigFileContent, ClassEvent)
        assert isinstance(self.failedUpdateConfigFileContent, Error)
        assert isinstance(self.failedUpdateConfigFileContent, Event)
        assert isinstance(self.failedUpdateConfigFileContent, MainClass)
        assert isinstance(self.failedUpdateConfigFileContent, Exception)

        assert self.failedUpdateConfigFileContent.id == 1
        assert self.failedUpdateConfigFileContent.targetFilePath == "data/report.toml"
        assert self.failedUpdateConfigFileContent.fileAction == "update"
        assert self.failedUpdateConfigFileContent.targetId == 42
        assert self.failedUpdateConfigFileContent.eventType == "configFileWriteError"
        assert self.failedUpdateConfigFileContent.event == "failed update config file content"
        assert self.failedUpdateConfigFileContent.eventCode == 500
        assert self.failedUpdateConfigFileContent.classType == "FailedUpdateConfigFileContent"
        assert self.failedUpdateConfigFileContent.className == "FailedUpdateConfigFileContent"
        assert self.failedUpdateConfigFileContent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateConfigFileContent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "update"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileWriteError"
        assert defaultErr.event == "failed update config file content"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateConfigFileContent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateConfigFileContent):
            raise defaultErr
        with self.assertRaises(ConfigFileWriteError):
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
            FailedUpdateConfigFileContent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent(fileAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateConfigFileContent.to_dict()
        createdError = FailedUpdateConfigFileContent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateConfigFileContent)
        assert isinstance(createdError, ConfigFileWriteError)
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
        assert createdError.fileAction == "update"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileContent.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateConfigFileContent.to_json()
        createdError = FailedUpdateConfigFileContent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateConfigFileContent)
        assert isinstance(createdError, ConfigFileWriteError)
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
            FailedUpdateConfigFileContent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileContent.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateConfigFileContent.to_bytes()
        createdError = FailedUpdateConfigFileContent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateConfigFileContent)
        assert isinstance(createdError, ConfigFileWriteError)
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
            FailedUpdateConfigFileContent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileContent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateConfigFileContent.set_target_from_file, self.failedUpdateConfigFileContent.set_target_from_instance):
            self.failedUpdateConfigFileContent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileContent.targetId == 55
            assert self.failedUpdateConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileContent.targetClassName == "CustomFile"
            assert self.failedUpdateConfigFileContent.targetClassId == 12
            assert self.failedUpdateConfigFileContent.targetClassCode == 0x120
            assert self.failedUpdateConfigFileContent.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileContent.targetFileName == sourceFile.fileName
            assert self.failedUpdateConfigFileContent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedUpdateConfigFileContent.lock()
        assert self.failedUpdateConfigFileContent.set_target_from_file(sourceFile) == False
        assert self.failedUpdateConfigFileContent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateConfigFileContent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateConfigFileContent.update({
            "targetFileSize": 88,
            "modifiedKeys": ["name", "level"],
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateConfigFileContent.targetFileSize == 88
        assert self.failedUpdateConfigFileContent.targetFilePath == "data/updated.toml"
        assert self.failedUpdateConfigFileContent.targetFileName == "updated.toml"
        assert self.failedUpdateConfigFileContent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateConfigFileContent.targetId == 43
        assert self.failedUpdateConfigFileContent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFileContent(
            modifiedKeys=["_identity"],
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
            description="instance of failed update config file content error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file content error_identity",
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
                FailedUpdateConfigFileContent.__init_from_dict__(instance.to_dict()),
                FailedUpdateConfigFileContent.__init_from_json__(instance.to_json()),
                FailedUpdateConfigFileContent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateConfigFileContent, FileEvent)
        assert isinstance(self.failedUpdateConfigFileContent, FileError)
        assert isinstance(self.failedUpdateConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateConfigFileContent, FileWriteError)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileOperationError)
        assert isinstance(self.failedUpdateConfigFileContent, ConfigFileWriteError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateConfigFileContent.set_target_from_file, self.failedUpdateConfigFileContent.set_target_from_instance):
            self.failedUpdateConfigFileContent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileContent.targetConfigIsValid == True
            assert self.failedUpdateConfigFileContent.targetConfigFormat == "toml"
            assert self.failedUpdateConfigFileContent.targetConfigIsComplete == True

            checksum = self.failedUpdateConfigFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateConfigFileContent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateConfigFileContent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileContent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateConfigFileContent, attrName, newValue)
            assert getattr(self.failedUpdateConfigFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateConfigFileContent, attrName, badValue)

            assert getattr(self.failedUpdateConfigFileContent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateConfigFileContent, attrName)
            assert getattr(self.failedUpdateConfigFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateConfigFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateConfigFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateConfigFileContent.check_attributes_conformity() == False
            assert self.failedUpdateConfigFileContent.to_dict() == {}
            assert str(self.failedUpdateConfigFileContent) == "class not conform"

            setattr(self.failedUpdateConfigFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateConfigFileContent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateConfigFileContent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateConfigFileContent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateConfigFileContent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateConfigFileContent.to_dict()
        checksum = self.failedUpdateConfigFileContent.checksum

        assert self.failedUpdateConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFileContent.from_dict("not_a_dict") == False
        assert self.failedUpdateConfigFileContent.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileContent.checksum == checksum

        with mock.patch.object(ConfigFileWriteError, "to_dict", return_value=False):
            assert self.failedUpdateConfigFileContent.to_dict() == {}
        with mock.patch.object(ConfigFileWriteError, "from_dict", return_value=False):
            assert self.failedUpdateConfigFileContent.from_dict(data) == False
        with mock.patch.object(ConfigFileWriteError, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateConfigFileContent.check_attributes_conformity() == False

        self.failedUpdateConfigFileContent.lock()
        assert self.failedUpdateConfigFileContent.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileContent.from_dict(data) == False


    """modifiedKeys tests"""
    def test_modifiedKeys(self):
        assert FailedUpdateConfigFileContent().modifiedKeys == []
        assert self.failedUpdateConfigFileContent.modifiedKeys == ["name", "level"]

        self.failedUpdateConfigFileContent.modifiedKeys = ["level"]
        assert self.failedUpdateConfigFileContent.modifiedKeys == ["level"]
        assert self.failedUpdateConfigFileContent.update({"modifiedKeys": ["name"]}) == True
        assert self.failedUpdateConfigFileContent.to_dict()["modifiedKeys"] == ["name"]
        assert "modifiedKeys: ['name']" in str(self.failedUpdateConfigFileContent)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                FailedUpdateConfigFileContent(modifiedKeys=badValue)
            with self.assertRaises(TypeError):
                self.failedUpdateConfigFileContent.modifiedKeys = badValue

        assert self.failedUpdateConfigFileContent.modifiedKeys == ["name"]
        self.failedUpdateConfigFileContent._modifiedKeys = [1]
        assert self.failedUpdateConfigFileContent.check_modifiedKeys_conformity() == False
        assert self.failedUpdateConfigFileContent.check_attributes_conformity() == False
        assert self.failedUpdateConfigFileContent.to_dict() == {}
        assert str(self.failedUpdateConfigFileContent) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.failedUpdateConfigFileContent.to_dict()

        assert self.failedUpdateConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFileContent.from_dict("not_a_dict") == False

        self.failedUpdateConfigFileContent.lock()
        assert self.failedUpdateConfigFileContent.update({"modifiedKeys": []}) == False
        assert self.failedUpdateConfigFileContent.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.failedUpdateConfigFileContent.modifiedKeys = []