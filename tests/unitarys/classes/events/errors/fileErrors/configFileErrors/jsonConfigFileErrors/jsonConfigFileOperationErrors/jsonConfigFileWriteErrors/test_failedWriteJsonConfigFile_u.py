"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedWriteJsonConfigFile import *

class Test_failedWriteJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedWriteJsonConfigFile

            attribute:
                failedWriteJsonConfigFile: class to test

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
        self.failedWriteJsonConfigFile = FailedWriteJsonConfigFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileWriteError",
            event="failed write json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedWriteJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedWriteJsonConfigFile",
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
        assert isinstance(self.failedWriteJsonConfigFile, FailedWriteJsonConfigFile)
        assert isinstance(self.failedWriteJsonConfigFile, FileWriteError)
        assert isinstance(self.failedWriteJsonConfigFile, FileWriteEvent)
        assert isinstance(self.failedWriteJsonConfigFile, FileOperationError)
        assert isinstance(self.failedWriteJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedWriteJsonConfigFile, ClassError)
        assert isinstance(self.failedWriteJsonConfigFile, ClassEvent)
        assert isinstance(self.failedWriteJsonConfigFile, Error)
        assert isinstance(self.failedWriteJsonConfigFile, Event)
        assert isinstance(self.failedWriteJsonConfigFile, MainClass)
        assert isinstance(self.failedWriteJsonConfigFile, Exception)

        assert self.failedWriteJsonConfigFile.id == 1
        assert self.failedWriteJsonConfigFile.targetFilePath == "data/report.json"
        assert self.failedWriteJsonConfigFile.fileAction == "write"
        assert self.failedWriteJsonConfigFile.targetId == 42
        assert self.failedWriteJsonConfigFile.eventType == "jsonConfigFileWriteError"
        assert self.failedWriteJsonConfigFile.event == "failed write json config file"
        assert self.failedWriteJsonConfigFile.eventCode == 500
        assert self.failedWriteJsonConfigFile.classType == "FailedWriteJsonConfigFile"
        assert self.failedWriteJsonConfigFile.className == "FailedWriteJsonConfigFile"
        assert self.failedWriteJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedWriteJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileWriteError"
        assert defaultErr.event == "failed write json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedWriteJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedWriteJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            FailedWriteJsonConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedWriteJsonConfigFile.to_dict()
        createdError = FailedWriteJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedWriteJsonConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonConfigFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedWriteJsonConfigFile.to_json()
        createdError = FailedWriteJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedWriteJsonConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedWriteJsonConfigFile.to_bytes()
        createdError = FailedWriteJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedWriteJsonConfigFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedWriteJsonConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedWriteJsonConfigFile.set_target_from_file, self.failedWriteJsonConfigFile.set_target_from_instance):
            self.failedWriteJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonConfigFile.targetId == 55
            assert self.failedWriteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedWriteJsonConfigFile.targetClassId == 12
            assert self.failedWriteJsonConfigFile.targetClassCode == 0x120
            assert self.failedWriteJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedWriteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedWriteJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedWriteJsonConfigFile.lock()
        assert self.failedWriteJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedWriteJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedWriteJsonConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedWriteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedWriteJsonConfigFile.update({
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
        assert self.failedWriteJsonConfigFile.targetFileSize == 88
        assert self.failedWriteJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedWriteJsonConfigFile.targetFileName == "updated.json"
        assert self.failedWriteJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedWriteJsonConfigFile.targetId == 43
        assert self.failedWriteJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedWriteJsonConfigFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            description="instance of failed write json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed write json config file error_identity",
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
                FailedWriteJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedWriteJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedWriteJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedWriteJsonConfigFile, FileEvent)
        assert isinstance(self.failedWriteJsonConfigFile, FileError)
        assert isinstance(self.failedWriteJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedWriteJsonConfigFile, FileOperationError)
        assert isinstance(self.failedWriteJsonConfigFile, FileWriteEvent)
        assert isinstance(self.failedWriteJsonConfigFile, FileWriteError)
        assert isinstance(self.failedWriteJsonConfigFile, FailedWriteFile)
        assert isinstance(self.failedWriteJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedWriteJsonConfigFile, JsonFileError)
        assert isinstance(self.failedWriteJsonConfigFile, JsonFileOperationError)
        assert isinstance(self.failedWriteJsonConfigFile, JsonFileWriteError)
        assert isinstance(self.failedWriteJsonConfigFile, FailedWriteJsonFile)
        assert isinstance(self.failedWriteJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedWriteJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedWriteJsonConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedWriteJsonConfigFile, ConfigFileWriteError)
        assert isinstance(self.failedWriteJsonConfigFile, FailedWriteConfigFile)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileOperationError)
        assert isinstance(self.failedWriteJsonConfigFile, JsonConfigFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedWriteJsonConfigFile.set_target_from_file, self.failedWriteJsonConfigFile.set_target_from_instance):
            self.failedWriteJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonConfigFile.targetJsonIsValid == True
            assert self.failedWriteJsonConfigFile.targetJsonRootType == "object"
            assert self.failedWriteJsonConfigFile.targetJsonLength == 2

            checksum = self.failedWriteJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedWriteJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedWriteJsonConfigFile, attrName, newValue)
            assert getattr(self.failedWriteJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteJsonConfigFile, attrName, badValue)

            assert getattr(self.failedWriteJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedWriteJsonConfigFile, attrName)
            assert getattr(self.failedWriteJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteJsonConfigFile.check_attributes_conformity() == False
            assert self.failedWriteJsonConfigFile.to_dict() == {}
            assert str(self.failedWriteJsonConfigFile) == "class not conform"

            setattr(self.failedWriteJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedWriteJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedWriteJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedWriteJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedWriteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteJsonConfigFile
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

        for setTarget in (self.failedWriteJsonConfigFile.set_target_from_file, self.failedWriteJsonConfigFile.set_target_from_instance):
            self.failedWriteJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedWriteJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteJsonConfigFile.targetConfigIsValid == True
            assert self.failedWriteJsonConfigFile.targetConfigFormat == "json"
            assert self.failedWriteJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedWriteJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedWriteJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedWriteJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedWriteJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedWriteJsonConfigFile, attrName, newValue)
            assert getattr(self.failedWriteJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedWriteJsonConfigFile, attrName, badValue)

            assert getattr(self.failedWriteJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedWriteJsonConfigFile, attrName)
            assert getattr(self.failedWriteJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedWriteJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedWriteJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedWriteJsonConfigFile.check_attributes_conformity() == False
            assert self.failedWriteJsonConfigFile.to_dict() == {}
            assert str(self.failedWriteJsonConfigFile) == "class not conform"

            setattr(self.failedWriteJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedWriteJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedWriteJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedWriteJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedWriteJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedWriteJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedWriteJsonConfigFile.to_dict()
        checksum = self.failedWriteJsonConfigFile.checksum

        assert self.failedWriteJsonConfigFile.update("not_a_dict") == False
        assert self.failedWriteJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedWriteJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedWriteJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedWriteJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedWriteJsonFile, "to_dict", return_value=False):
            assert self.failedWriteJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedWriteJsonFile, "from_dict", return_value=False):
            assert self.failedWriteJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedWriteJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedWriteJsonConfigFile.check_attributes_conformity() == False

        self.failedWriteJsonConfigFile.lock()
        assert self.failedWriteJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedWriteJsonConfigFile.from_dict(data) == False