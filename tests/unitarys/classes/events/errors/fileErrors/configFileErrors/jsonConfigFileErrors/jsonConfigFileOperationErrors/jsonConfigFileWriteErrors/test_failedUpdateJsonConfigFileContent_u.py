"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedUpdateJsonConfigFileContent import *

class Test_failedUpdateJsonConfigFileContent_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileContent

            attribute:
                failedUpdateJsonConfigFileContent: class to test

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
        self.failedUpdateJsonConfigFileContent = FailedUpdateJsonConfigFileContent(
            id=1,
            modifiedKeys=["name", "level"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="update",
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
            event="failed update json config file content",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonConfigFileContent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonConfigFileContent",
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
        assert isinstance(self.failedUpdateJsonConfigFileContent, FailedUpdateJsonConfigFileContent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileWriteError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ClassError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ClassEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, Error)
        assert isinstance(self.failedUpdateJsonConfigFileContent, Event)
        assert isinstance(self.failedUpdateJsonConfigFileContent, MainClass)
        assert isinstance(self.failedUpdateJsonConfigFileContent, Exception)

        assert self.failedUpdateJsonConfigFileContent.id == 1
        assert self.failedUpdateJsonConfigFileContent.targetFilePath == "data/report.json"
        assert self.failedUpdateJsonConfigFileContent.fileAction == "update"
        assert self.failedUpdateJsonConfigFileContent.targetId == 42
        assert self.failedUpdateJsonConfigFileContent.eventType == "jsonConfigFileWriteError"
        assert self.failedUpdateJsonConfigFileContent.event == "failed update json config file content"
        assert self.failedUpdateJsonConfigFileContent.eventCode == 500
        assert self.failedUpdateJsonConfigFileContent.classType == "FailedUpdateJsonConfigFileContent"
        assert self.failedUpdateJsonConfigFileContent.className == "FailedUpdateJsonConfigFileContent"
        assert self.failedUpdateJsonConfigFileContent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonConfigFileContent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "update"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileWriteError"
        assert defaultErr.event == "failed update json config file content"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonConfigFileContent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonConfigFileContent):
            raise defaultErr
        with self.assertRaises(JsonConfigFileWriteError):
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
            FailedUpdateJsonConfigFileContent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(fileAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonConfigFileContent.to_dict()
        createdError = FailedUpdateJsonConfigFileContent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonConfigFileContent)
        assert isinstance(createdError, JsonConfigFileWriteError)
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
        assert createdError.fileAction == "update"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileContent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonConfigFileContent.to_json()
        createdError = FailedUpdateJsonConfigFileContent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonConfigFileContent)
        assert isinstance(createdError, JsonConfigFileWriteError)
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
            FailedUpdateJsonConfigFileContent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileContent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonConfigFileContent.to_bytes()
        createdError = FailedUpdateJsonConfigFileContent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonConfigFileContent)
        assert isinstance(createdError, JsonConfigFileWriteError)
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
            FailedUpdateJsonConfigFileContent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileContent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonConfigFileContent.set_target_from_file, self.failedUpdateJsonConfigFileContent.set_target_from_instance):
            self.failedUpdateJsonConfigFileContent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileContent.targetId == 55
            assert self.failedUpdateJsonConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileContent.targetClassName == "CustomFile"
            assert self.failedUpdateJsonConfigFileContent.targetClassId == 12
            assert self.failedUpdateJsonConfigFileContent.targetClassCode == 0x120
            assert self.failedUpdateJsonConfigFileContent.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileContent.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonConfigFileContent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedUpdateJsonConfigFileContent.lock()
        assert self.failedUpdateJsonConfigFileContent.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonConfigFileContent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonConfigFileContent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonConfigFileContent.update({
            "targetFileSize": 88,
            "modifiedKeys": ["name", "level"],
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
        assert self.failedUpdateJsonConfigFileContent.targetFileSize == 88
        assert self.failedUpdateJsonConfigFileContent.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonConfigFileContent.targetFileName == "updated.json"
        assert self.failedUpdateJsonConfigFileContent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonConfigFileContent.targetId == 43
        assert self.failedUpdateJsonConfigFileContent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonConfigFileContent(
            modifiedKeys=["_identity"],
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
            description="instance of failed update json config file content error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json config file content error_identity",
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
                FailedUpdateJsonConfigFileContent.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonConfigFileContent.__init_from_json__(instance.to_json()),
                FailedUpdateJsonConfigFileContent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FileWriteError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonFileError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonFileOperationError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonFileWriteError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FailedUpdateJsonFileContent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ConfigFileOperationError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, ConfigFileWriteError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, FailedUpdateConfigFileContent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileOperationError)
        assert isinstance(self.failedUpdateJsonConfigFileContent, JsonConfigFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFileContent.set_target_from_file, self.failedUpdateJsonConfigFileContent.set_target_from_instance):
            self.failedUpdateJsonConfigFileContent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileContent.targetJsonIsValid == True
            assert self.failedUpdateJsonConfigFileContent.targetJsonRootType == "object"
            assert self.failedUpdateJsonConfigFileContent.targetJsonLength == 2

            checksum = self.failedUpdateJsonConfigFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileContent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileContent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonConfigFileContent, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileContent, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileContent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileContent, attrName)
            assert getattr(self.failedUpdateJsonConfigFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileContent.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileContent) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileContent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonConfigFileContent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileContent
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

        for setTarget in (self.failedUpdateJsonConfigFileContent.set_target_from_file, self.failedUpdateJsonConfigFileContent.set_target_from_instance):
            self.failedUpdateJsonConfigFileContent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileContent.targetConfigIsValid == True
            assert self.failedUpdateJsonConfigFileContent.targetConfigFormat == "json"
            assert self.failedUpdateJsonConfigFileContent.targetConfigIsComplete == True

            checksum = self.failedUpdateJsonConfigFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileContent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileContent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileContent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateJsonConfigFileContent, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileContent, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileContent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileContent, attrName)
            assert getattr(self.failedUpdateJsonConfigFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileContent.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileContent) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileContent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateJsonConfigFileContent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateJsonConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileContent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateJsonConfigFileContent.to_dict()
        checksum = self.failedUpdateJsonConfigFileContent.checksum

        assert self.failedUpdateJsonConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFileContent.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileContent.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileContent.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileContent, "to_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileContent.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileContent, "from_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileContent.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileContent, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == False

        self.failedUpdateJsonConfigFileContent.lock()
        assert self.failedUpdateJsonConfigFileContent.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileContent.from_dict(data) == False


    """modifiedKeys tests"""
    def test_modifiedKeys(self):
        assert FailedUpdateJsonConfigFileContent().modifiedKeys == []
        assert self.failedUpdateJsonConfigFileContent.modifiedKeys == ["name", "level"]

        self.failedUpdateJsonConfigFileContent.modifiedKeys = ["level"]
        assert self.failedUpdateJsonConfigFileContent.modifiedKeys == ["level"]
        assert self.failedUpdateJsonConfigFileContent.update({"modifiedKeys": ["name"]}) == True
        assert self.failedUpdateJsonConfigFileContent.to_dict()["modifiedKeys"] == ["name"]
        assert "modifiedKeys: ['name']" in str(self.failedUpdateJsonConfigFileContent)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                FailedUpdateJsonConfigFileContent(modifiedKeys=badValue)
            with self.assertRaises(TypeError):
                self.failedUpdateJsonConfigFileContent.modifiedKeys = badValue

        assert self.failedUpdateJsonConfigFileContent.modifiedKeys == ["name"]
        self.failedUpdateJsonConfigFileContent._modifiedKeys = [1]
        assert self.failedUpdateJsonConfigFileContent.check_modifiedKeys_conformity() == False
        assert self.failedUpdateJsonConfigFileContent.check_attributes_conformity() == False
        assert self.failedUpdateJsonConfigFileContent.to_dict() == {}
        assert str(self.failedUpdateJsonConfigFileContent) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.failedUpdateJsonConfigFileContent.to_dict()

        assert self.failedUpdateJsonConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFileContent.from_dict("not_a_dict") == False

        self.failedUpdateJsonConfigFileContent.lock()
        assert self.failedUpdateJsonConfigFileContent.update({"modifiedKeys": []}) == False
        assert self.failedUpdateJsonConfigFileContent.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.failedUpdateJsonConfigFileContent.modifiedKeys = []