"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFilePath import *

class Test_failedUpdateConfigFilePath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFilePath

            attribute:
                failedUpdateConfigFilePath: class to test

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
        self.failedUpdateConfigFilePath = FailedUpdateConfigFilePath(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            eventType="configFileMetadataError",
            event="failed update config file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateConfigFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateConfigFilePath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFilePathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateConfigFilePath, FailedUpdateConfigFilePath)
        assert isinstance(self.failedUpdateConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateConfigFilePath, ClassMetadataError)
        assert isinstance(self.failedUpdateConfigFilePath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateConfigFilePath, ClassError)
        assert isinstance(self.failedUpdateConfigFilePath, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFilePath, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFilePath, ClassEvent)
        assert isinstance(self.failedUpdateConfigFilePath, Error)
        assert isinstance(self.failedUpdateConfigFilePath, Event)
        assert isinstance(self.failedUpdateConfigFilePath, MainClass)
        assert isinstance(self.failedUpdateConfigFilePath, Exception)

        assert self.failedUpdateConfigFilePath.id == 1
        assert self.failedUpdateConfigFilePath.metadataField == "filePath"
        assert self.failedUpdateConfigFilePath.modifiedKeys == ["filePath"]
        assert self.failedUpdateConfigFilePath.targetId == 42
        assert self.failedUpdateConfigFilePath.eventType == "configFileMetadataError"
        assert self.failedUpdateConfigFilePath.event == "failed update config file path"
        assert self.failedUpdateConfigFilePath.eventCode == 500
        assert self.failedUpdateConfigFilePath.classType == "FailedUpdateConfigFilePath"
        assert self.failedUpdateConfigFilePath.className == "FailedUpdateConfigFilePath"
        assert self.failedUpdateConfigFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateConfigFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "filePath"
        assert defaultErr.modifiedKeys == ["filePath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileMetadataError"
        assert defaultErr.event == "failed update config file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateConfigFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateConfigFilePath):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateConfigFilePath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateConfigFilePath.to_dict()
        createdError = FailedUpdateConfigFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "filePath"
        assert createdError.modifiedKeys == ["filePath"]
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFilePath.__init_from_dict__({"metadataField": "filePath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateConfigFilePath.to_json()
        createdError = FailedUpdateConfigFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFilePath.__init_from_json__(json.dumps({"metadataField": "filePath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateConfigFilePath.to_bytes()
        createdError = FailedUpdateConfigFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFilePath.__init_from_bytes__(json.dumps({"metadataField": "filePath"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateConfigFilePath.set_target_from_file, self.failedUpdateConfigFilePath.set_target_from_instance):
            self.failedUpdateConfigFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFilePath.targetId == 55
            assert self.failedUpdateConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFilePath.targetClassName == "CustomFile"
            assert self.failedUpdateConfigFilePath.targetClassId == 12
            assert self.failedUpdateConfigFilePath.targetClassCode == 0x120
            assert self.failedUpdateConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFilePath.targetFileName == sourceFile.fileName
            assert self.failedUpdateConfigFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateConfigFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateConfigFilePath.targetId == 55
            assert self.failedUpdateConfigFilePath.targetFileSize == sourceFile.fileSize

        self.failedUpdateConfigFilePath.lock()
        assert self.failedUpdateConfigFilePath.set_target_from_file(sourceFile) == False
        assert self.failedUpdateConfigFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateConfigFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateConfigFilePath.update({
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
        assert self.failedUpdateConfigFilePath.targetFilePath == "data/updated.toml"
        assert self.failedUpdateConfigFilePath.targetFileName == "updated.toml"
        assert self.failedUpdateConfigFilePath.targetFileSize == 88
        assert self.failedUpdateConfigFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateConfigFilePath.targetId == 43
        assert self.failedUpdateConfigFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFilePath(
            metadataField="filePath_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update config file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update config file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file path error_identity",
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
                FailedUpdateConfigFilePath.__init_from_dict__(instance.to_dict()),
                FailedUpdateConfigFilePath.__init_from_json__(instance.to_json()),
                FailedUpdateConfigFilePath.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateConfigFilePath, FileEvent)
        assert isinstance(self.failedUpdateConfigFilePath, FileError)
        assert isinstance(self.failedUpdateConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateConfigFilePath, FailedUpdateFilePath)
        assert isinstance(self.failedUpdateConfigFilePath, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFilePath, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFilePath, ConfigFileMetadataError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateConfigFilePath.set_target_from_file, self.failedUpdateConfigFilePath.set_target_from_instance):
            self.failedUpdateConfigFilePath.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFilePath.targetConfigIsValid == True
            assert self.failedUpdateConfigFilePath.targetConfigFormat == "toml"
            assert self.failedUpdateConfigFilePath.targetConfigIsComplete == True

            checksum = self.failedUpdateConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateConfigFilePath.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateConfigFilePath()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFilePath(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateConfigFilePath, attrName, newValue)
            assert getattr(self.failedUpdateConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateConfigFilePath, attrName, badValue)

            assert getattr(self.failedUpdateConfigFilePath, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateConfigFilePath, attrName)
            assert getattr(self.failedUpdateConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateConfigFilePath.check_attributes_conformity() == False
            assert self.failedUpdateConfigFilePath.to_dict() == {}
            assert str(self.failedUpdateConfigFilePath) == "class not conform"

            setattr(self.failedUpdateConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateConfigFilePath.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateConfigFilePath.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateConfigFilePath.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateConfigFilePath
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateConfigFilePath.to_dict()
        checksum = self.failedUpdateConfigFilePath.checksum

        assert self.failedUpdateConfigFilePath.update("not_a_dict") == False
        assert self.failedUpdateConfigFilePath.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFilePath.from_dict("not_a_dict") == False
        assert self.failedUpdateConfigFilePath.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFilePath.checksum == checksum

        with mock.patch.object(FailedUpdateFilePath, "to_dict", return_value=False):
            assert self.failedUpdateConfigFilePath.to_dict() == {}
        with mock.patch.object(FailedUpdateFilePath, "from_dict", return_value=False):
            assert self.failedUpdateConfigFilePath.from_dict(data) == False
        with mock.patch.object(FailedUpdateFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateConfigFilePath.check_attributes_conformity() == False

        self.failedUpdateConfigFilePath.lock()
        assert self.failedUpdateConfigFilePath.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFilePath.from_dict(data) == False