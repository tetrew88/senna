"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedCopyJsonConfigFile import *

class Test_failedCopyJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedCopyJsonConfigFile

            attribute:
                failedCopyJsonConfigFile: class to test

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
        self.failedCopyJsonConfigFile = FailedCopyJsonConfigFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="copy",
            destinationPath="data/archive/report.json",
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
            event="failed copy json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCopyJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCopyJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCopyFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCopyJsonConfigFile, FailedCopyJsonConfigFile)
        assert isinstance(self.failedCopyJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedCopyJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedCopyJsonConfigFile, FileOperationError)
        assert isinstance(self.failedCopyJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedCopyJsonConfigFile, ClassError)
        assert isinstance(self.failedCopyJsonConfigFile, ClassEvent)
        assert isinstance(self.failedCopyJsonConfigFile, Error)
        assert isinstance(self.failedCopyJsonConfigFile, Event)
        assert isinstance(self.failedCopyJsonConfigFile, MainClass)
        assert isinstance(self.failedCopyJsonConfigFile, Exception)

        assert self.failedCopyJsonConfigFile.id == 1
        assert self.failedCopyJsonConfigFile.targetFilePath == "data/report.json"
        assert self.failedCopyJsonConfigFile.fileAction == "copy"
        assert self.failedCopyJsonConfigFile.destinationPath == "data/archive/report.json"
        assert self.failedCopyJsonConfigFile.targetId == 42
        assert self.failedCopyJsonConfigFile.eventType == "jsonConfigFileManipulationError"
        assert self.failedCopyJsonConfigFile.event == "failed copy json config file"
        assert self.failedCopyJsonConfigFile.eventCode == 500
        assert self.failedCopyJsonConfigFile.classType == "FailedCopyJsonConfigFile"
        assert self.failedCopyJsonConfigFile.className == "FailedCopyJsonConfigFile"
        assert self.failedCopyJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCopyJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "copy"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileManipulationError"
        assert defaultErr.event == "failed copy json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCopyJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCopyJsonConfigFile):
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
            FailedCopyJsonConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCopyJsonConfigFile.to_dict()
        createdError = FailedCopyJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCopyJsonConfigFile)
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
        assert createdError.fileAction == "copy"
        assert createdError.destinationPath == "data/archive/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCopyJsonConfigFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCopyJsonConfigFile.to_json()
        createdError = FailedCopyJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCopyJsonConfigFile)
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
            FailedCopyJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCopyJsonConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCopyJsonConfigFile.to_bytes()
        createdError = FailedCopyJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCopyJsonConfigFile)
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
            FailedCopyJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCopyJsonConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCopyJsonConfigFile.set_target_from_file, self.failedCopyJsonConfigFile.set_target_from_instance):
            self.failedCopyJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCopyJsonConfigFile.targetId == 55
            assert self.failedCopyJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedCopyJsonConfigFile.targetClassId == 12
            assert self.failedCopyJsonConfigFile.targetClassCode == 0x120
            assert self.failedCopyJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedCopyJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedCopyJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedCopyJsonConfigFile.lock()
        assert self.failedCopyJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedCopyJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCopyJsonConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCopyJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCopyJsonConfigFile.update({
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
        assert self.failedCopyJsonConfigFile.targetFileSize == 88
        assert self.failedCopyJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedCopyJsonConfigFile.targetFileName == "updated.json"
        assert self.failedCopyJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCopyJsonConfigFile.targetId == 43
        assert self.failedCopyJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCopyJsonConfigFile(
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
            event="failed copy file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCopyFile_identity",
            description="instance of failed copy json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCopyFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed copy json config file error_identity",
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
                FailedCopyJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedCopyJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedCopyJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCopyJsonConfigFile, FileEvent)
        assert isinstance(self.failedCopyJsonConfigFile, FileError)
        assert isinstance(self.failedCopyJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedCopyJsonConfigFile, FileOperationError)
        assert isinstance(self.failedCopyJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedCopyJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedCopyJsonConfigFile, FailedCopyFile)
        assert isinstance(self.failedCopyJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedCopyJsonConfigFile, JsonFileError)
        assert isinstance(self.failedCopyJsonConfigFile, JsonFileOperationError)
        assert isinstance(self.failedCopyJsonConfigFile, JsonFileManipulationError)
        assert isinstance(self.failedCopyJsonConfigFile, FailedCopyJsonFile)
        assert isinstance(self.failedCopyJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCopyJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedCopyJsonConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedCopyJsonConfigFile, ConfigFileManipulationError)
        assert isinstance(self.failedCopyJsonConfigFile, FailedCopyConfigFile)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileOperationError)
        assert isinstance(self.failedCopyJsonConfigFile, JsonConfigFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCopyJsonConfigFile.set_target_from_file, self.failedCopyJsonConfigFile.set_target_from_instance):
            self.failedCopyJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCopyJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyJsonConfigFile.targetJsonIsValid == True
            assert self.failedCopyJsonConfigFile.targetJsonRootType == "object"
            assert self.failedCopyJsonConfigFile.targetJsonLength == 2

            checksum = self.failedCopyJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCopyJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCopyJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCopyJsonConfigFile, attrName, newValue)
            assert getattr(self.failedCopyJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCopyJsonConfigFile, attrName, badValue)

            assert getattr(self.failedCopyJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCopyJsonConfigFile, attrName)
            assert getattr(self.failedCopyJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCopyJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCopyJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCopyJsonConfigFile.check_attributes_conformity() == False
            assert self.failedCopyJsonConfigFile.to_dict() == {}
            assert str(self.failedCopyJsonConfigFile) == "class not conform"

            setattr(self.failedCopyJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedCopyJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCopyJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCopyJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCopyJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCopyJsonConfigFile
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

        for setTarget in (self.failedCopyJsonConfigFile.set_target_from_file, self.failedCopyJsonConfigFile.set_target_from_instance):
            self.failedCopyJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCopyJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyJsonConfigFile.targetConfigIsValid == True
            assert self.failedCopyJsonConfigFile.targetConfigFormat == "json"
            assert self.failedCopyJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedCopyJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCopyJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCopyJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCopyJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCopyJsonConfigFile, attrName, newValue)
            assert getattr(self.failedCopyJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCopyJsonConfigFile, attrName, badValue)

            assert getattr(self.failedCopyJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCopyJsonConfigFile, attrName)
            assert getattr(self.failedCopyJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCopyJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCopyJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCopyJsonConfigFile.check_attributes_conformity() == False
            assert self.failedCopyJsonConfigFile.to_dict() == {}
            assert str(self.failedCopyJsonConfigFile) == "class not conform"

            setattr(self.failedCopyJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedCopyJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCopyJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCopyJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCopyJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCopyJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCopyJsonConfigFile.to_dict()
        checksum = self.failedCopyJsonConfigFile.checksum

        assert self.failedCopyJsonConfigFile.update("not_a_dict") == False
        assert self.failedCopyJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedCopyJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedCopyJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCopyJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedCopyJsonFile, "to_dict", return_value=False):
            assert self.failedCopyJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedCopyJsonFile, "from_dict", return_value=False):
            assert self.failedCopyJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedCopyJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedCopyJsonConfigFile.check_attributes_conformity() == False

        self.failedCopyJsonConfigFile.lock()
        assert self.failedCopyJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedCopyJsonConfigFile.from_dict(data) == False