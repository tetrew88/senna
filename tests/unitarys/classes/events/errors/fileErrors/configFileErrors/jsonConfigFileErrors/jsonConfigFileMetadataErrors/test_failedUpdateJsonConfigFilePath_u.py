"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFilePath import *

class Test_failedUpdateJsonConfigFilePath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFilePath

            attribute:
                failedUpdateJsonConfigFilePath: class to test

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
        self.failedUpdateJsonConfigFilePath = FailedUpdateJsonConfigFilePath(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileMetadataError",
            event="failed update json config file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonConfigFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonConfigFilePath",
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
        assert isinstance(self.failedUpdateJsonConfigFilePath, FailedUpdateJsonConfigFilePath)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ClassError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ClassEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, Error)
        assert isinstance(self.failedUpdateJsonConfigFilePath, Event)
        assert isinstance(self.failedUpdateJsonConfigFilePath, MainClass)
        assert isinstance(self.failedUpdateJsonConfigFilePath, Exception)

        assert self.failedUpdateJsonConfigFilePath.id == 1
        assert self.failedUpdateJsonConfigFilePath.metadataField == "filePath"
        assert self.failedUpdateJsonConfigFilePath.modifiedKeys == ["filePath"]
        assert self.failedUpdateJsonConfigFilePath.targetId == 42
        assert self.failedUpdateJsonConfigFilePath.eventType == "jsonConfigFileMetadataError"
        assert self.failedUpdateJsonConfigFilePath.event == "failed update json config file path"
        assert self.failedUpdateJsonConfigFilePath.eventCode == 500
        assert self.failedUpdateJsonConfigFilePath.classType == "FailedUpdateJsonConfigFilePath"
        assert self.failedUpdateJsonConfigFilePath.className == "FailedUpdateJsonConfigFilePath"
        assert self.failedUpdateJsonConfigFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonConfigFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "filePath"
        assert defaultErr.modifiedKeys == ["filePath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileMetadataError"
        assert defaultErr.event == "failed update json config file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonConfigFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonConfigFilePath):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonConfigFilePath.to_dict()
        createdError = FailedUpdateJsonConfigFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "filePath"
        assert createdError.modifiedKeys == ["filePath"]
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFilePath.__init_from_dict__({"metadataField": "filePath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonConfigFilePath.to_json()
        createdError = FailedUpdateJsonConfigFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFilePath.__init_from_json__(json.dumps({"metadataField": "filePath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonConfigFilePath.to_bytes()
        createdError = FailedUpdateJsonConfigFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFilePath.__init_from_bytes__(json.dumps({"metadataField": "filePath"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateJsonConfigFilePath.set_target_from_file, self.failedUpdateJsonConfigFilePath.set_target_from_instance):
            self.failedUpdateJsonConfigFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFilePath.targetId == 55
            assert self.failedUpdateJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFilePath.targetClassName == "CustomFile"
            assert self.failedUpdateJsonConfigFilePath.targetClassId == 12
            assert self.failedUpdateJsonConfigFilePath.targetClassCode == 0x120
            assert self.failedUpdateJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFilePath.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonConfigFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonConfigFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonConfigFilePath.targetId == 55
            assert self.failedUpdateJsonConfigFilePath.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonConfigFilePath.lock()
        assert self.failedUpdateJsonConfigFilePath.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonConfigFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonConfigFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonConfigFilePath.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateJsonConfigFilePath.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonConfigFilePath.targetFileName == "updated.json"
        assert self.failedUpdateJsonConfigFilePath.targetFileSize == 88
        assert self.failedUpdateJsonConfigFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonConfigFilePath.targetId == 43
        assert self.failedUpdateJsonConfigFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonConfigFilePath(
            metadataField="filePath_identity",
            modifiedKeys=['description', 'tags'],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed update json config file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update json config file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json config file path error_identity",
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
                FailedUpdateJsonConfigFilePath.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonConfigFilePath.__init_from_json__(instance.to_json()),
                FailedUpdateJsonConfigFilePath.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateJsonConfigFilePath, FileEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FileError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FailedUpdateFilePath)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonFileError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FailedUpdateJsonFilePath)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, FailedUpdateConfigFilePath)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFilePath, JsonConfigFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFilePath.set_target_from_file, self.failedUpdateJsonConfigFilePath.set_target_from_instance):
            self.failedUpdateJsonConfigFilePath.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFilePath.targetJsonIsValid == True
            assert self.failedUpdateJsonConfigFilePath.targetJsonRootType == "object"
            assert self.failedUpdateJsonConfigFilePath.targetJsonLength == 2

            checksum = self.failedUpdateJsonConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFilePath.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonConfigFilePath()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonConfigFilePath, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFilePath, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFilePath, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFilePath, attrName)
            assert getattr(self.failedUpdateJsonConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFilePath.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFilePath.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFilePath) == "class not conform"

            setattr(self.failedUpdateJsonConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFilePath.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFilePath.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonConfigFilePath.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFilePath
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFilePath.set_target_from_file, self.failedUpdateJsonConfigFilePath.set_target_from_instance):
            self.failedUpdateJsonConfigFilePath.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFilePath.targetConfigIsValid == True
            assert self.failedUpdateJsonConfigFilePath.targetConfigFormat == "json"
            assert self.failedUpdateJsonConfigFilePath.targetConfigIsComplete == True

            checksum = self.failedUpdateJsonConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFilePath.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateJsonConfigFilePath()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFilePath(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateJsonConfigFilePath, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFilePath, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFilePath, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFilePath, attrName)
            assert getattr(self.failedUpdateJsonConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFilePath.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFilePath.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFilePath) == "class not conform"

            setattr(self.failedUpdateJsonConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFilePath.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFilePath.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateJsonConfigFilePath.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFilePath
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateJsonConfigFilePath.to_dict()
        checksum = self.failedUpdateJsonConfigFilePath.checksum

        assert self.failedUpdateJsonConfigFilePath.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFilePath.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFilePath.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonConfigFilePath.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFilePath.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFilePath, "to_dict", return_value=False):
            assert self.failedUpdateJsonConfigFilePath.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFilePath, "from_dict", return_value=False):
            assert self.failedUpdateJsonConfigFilePath.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonConfigFilePath.check_attributes_conformity() == False

        self.failedUpdateJsonConfigFilePath.lock()
        assert self.failedUpdateJsonConfigFilePath.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFilePath.from_dict(data) == False