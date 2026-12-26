"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedDeleteJsonConfigFile import *

class Test_failedDeleteJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedDeleteJsonConfigFile

            attribute:
                failedDeleteJsonConfigFile: class to test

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
        self.failedDeleteJsonConfigFile = FailedDeleteJsonConfigFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileManipulationError",
            event="failed delete json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeleteJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeleteJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeleteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeleteJsonConfigFile, FailedDeleteJsonConfigFile)
        assert isinstance(self.failedDeleteJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, FileOperationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, ClassError)
        assert isinstance(self.failedDeleteJsonConfigFile, ClassEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, Error)
        assert isinstance(self.failedDeleteJsonConfigFile, Event)
        assert isinstance(self.failedDeleteJsonConfigFile, MainClass)
        assert isinstance(self.failedDeleteJsonConfigFile, Exception)

        assert self.failedDeleteJsonConfigFile.id == 1
        assert self.failedDeleteJsonConfigFile.targetFilePath == "data/report.json"
        assert self.failedDeleteJsonConfigFile.fileAction == "delete"
        assert self.failedDeleteJsonConfigFile.destinationPath == ""
        assert self.failedDeleteJsonConfigFile.targetId == 42
        assert self.failedDeleteJsonConfigFile.eventType == "jsonConfigFileManipulationError"
        assert self.failedDeleteJsonConfigFile.event == "failed delete json config file"
        assert self.failedDeleteJsonConfigFile.eventCode == 500
        assert self.failedDeleteJsonConfigFile.classType == "FailedDeleteJsonConfigFile"
        assert self.failedDeleteJsonConfigFile.className == "FailedDeleteJsonConfigFile"
        assert self.failedDeleteJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeleteJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "delete"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileManipulationError"
        assert defaultErr.event == "failed delete json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeleteJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeleteJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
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
            FailedDeleteJsonConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeleteJsonConfigFile.to_dict()
        createdError = FailedDeleteJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeleteJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "delete"
        assert createdError.destinationPath == ""
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonConfigFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeleteJsonConfigFile.to_json()
        createdError = FailedDeleteJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeleteJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeleteJsonConfigFile.to_bytes()
        createdError = FailedDeleteJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeleteJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeleteJsonConfigFile.set_target_from_file, self.failedDeleteJsonConfigFile.set_target_from_instance):
            self.failedDeleteJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteJsonConfigFile.targetId == 55
            assert self.failedDeleteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedDeleteJsonConfigFile.targetClassId == 12
            assert self.failedDeleteJsonConfigFile.targetClassCode == 0x120
            assert self.failedDeleteJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeleteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedDeleteJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedDeleteJsonConfigFile.lock()
        assert self.failedDeleteJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedDeleteJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeleteJsonConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeleteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeleteJsonConfigFile.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDeleteJsonConfigFile.targetFileSize == 88
        assert self.failedDeleteJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedDeleteJsonConfigFile.targetFileName == "updated.json"
        assert self.failedDeleteJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeleteJsonConfigFile.targetId == 43
        assert self.failedDeleteJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeleteJsonConfigFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="failed delete file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeleteFile_identity",
            description="instance of failed delete json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeleteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed delete json config file error_identity",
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
                FailedDeleteJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedDeleteJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedDeleteJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDeleteJsonConfigFile, FileEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, FileError)
        assert isinstance(self.failedDeleteJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, FileOperationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FailedDeleteFile)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonFileError)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonFileOperationError)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonFileManipulationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FailedDeleteJsonFile)
        assert isinstance(self.failedDeleteJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedDeleteJsonConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedDeleteJsonConfigFile, ConfigFileManipulationError)
        assert isinstance(self.failedDeleteJsonConfigFile, FailedDeleteConfigFile)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileOperationError)
        assert isinstance(self.failedDeleteJsonConfigFile, JsonConfigFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedDeleteJsonConfigFile.set_target_from_file, self.failedDeleteJsonConfigFile.set_target_from_instance):
            self.failedDeleteJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteJsonConfigFile.targetJsonIsValid == True
            assert self.failedDeleteJsonConfigFile.targetJsonRootType == "object"
            assert self.failedDeleteJsonConfigFile.targetJsonLength == 2

            checksum = self.failedDeleteJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeleteJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedDeleteJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedDeleteJsonConfigFile, attrName, newValue)
            assert getattr(self.failedDeleteJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeleteJsonConfigFile, attrName, badValue)

            assert getattr(self.failedDeleteJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeleteJsonConfigFile, attrName)
            assert getattr(self.failedDeleteJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeleteJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeleteJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeleteJsonConfigFile.check_attributes_conformity() == False
            assert self.failedDeleteJsonConfigFile.to_dict() == {}
            assert str(self.failedDeleteJsonConfigFile) == "class not conform"

            setattr(self.failedDeleteJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedDeleteJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedDeleteJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedDeleteJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedDeleteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeleteJsonConfigFile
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

        for setTarget in (self.failedDeleteJsonConfigFile.set_target_from_file, self.failedDeleteJsonConfigFile.set_target_from_instance):
            self.failedDeleteJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteJsonConfigFile.targetConfigIsValid == True
            assert self.failedDeleteJsonConfigFile.targetConfigFormat == "json"
            assert self.failedDeleteJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedDeleteJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeleteJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedDeleteJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedDeleteJsonConfigFile, attrName, newValue)
            assert getattr(self.failedDeleteJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeleteJsonConfigFile, attrName, badValue)

            assert getattr(self.failedDeleteJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDeleteJsonConfigFile, attrName)
            assert getattr(self.failedDeleteJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeleteJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeleteJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeleteJsonConfigFile.check_attributes_conformity() == False
            assert self.failedDeleteJsonConfigFile.to_dict() == {}
            assert str(self.failedDeleteJsonConfigFile) == "class not conform"

            setattr(self.failedDeleteJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedDeleteJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedDeleteJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedDeleteJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedDeleteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeleteJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedDeleteJsonConfigFile.to_dict()
        checksum = self.failedDeleteJsonConfigFile.checksum

        assert self.failedDeleteJsonConfigFile.update("not_a_dict") == False
        assert self.failedDeleteJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedDeleteJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedDeleteJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedDeleteJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedDeleteJsonFile, "to_dict", return_value=False):
            assert self.failedDeleteJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedDeleteJsonFile, "from_dict", return_value=False):
            assert self.failedDeleteJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedDeleteJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeleteJsonConfigFile.check_attributes_conformity() == False

        self.failedDeleteJsonConfigFile.lock()
        assert self.failedDeleteJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedDeleteJsonConfigFile.from_dict(data) == False