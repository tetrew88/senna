"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedUpdateJsonFileContent import *

class Test_failedUpdateJsonFileContent_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileContent

            attribute:
                failedUpdateJsonFileContent: class to test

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
        self.failedUpdateJsonFileContent = FailedUpdateJsonFileContent(
            id=1,
            modifiedKeys=["name", "level"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileWriteError",
            event="failed update json file content",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonFileContent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonFileContent",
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
        assert isinstance(self.failedUpdateJsonFileContent, FailedUpdateJsonFileContent)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileWriteError)
        assert isinstance(self.failedUpdateJsonFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateJsonFileContent, FileOperationError)
        assert isinstance(self.failedUpdateJsonFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileContent, ClassError)
        assert isinstance(self.failedUpdateJsonFileContent, ClassEvent)
        assert isinstance(self.failedUpdateJsonFileContent, Error)
        assert isinstance(self.failedUpdateJsonFileContent, Event)
        assert isinstance(self.failedUpdateJsonFileContent, MainClass)
        assert isinstance(self.failedUpdateJsonFileContent, Exception)

        assert self.failedUpdateJsonFileContent.id == 1
        assert self.failedUpdateJsonFileContent.targetFilePath == "data/report.json"
        assert self.failedUpdateJsonFileContent.fileAction == "update"
        assert self.failedUpdateJsonFileContent.targetId == 42
        assert self.failedUpdateJsonFileContent.eventType == "jsonFileWriteError"
        assert self.failedUpdateJsonFileContent.event == "failed update json file content"
        assert self.failedUpdateJsonFileContent.eventCode == 500
        assert self.failedUpdateJsonFileContent.classType == "FailedUpdateJsonFileContent"
        assert self.failedUpdateJsonFileContent.className == "FailedUpdateJsonFileContent"
        assert self.failedUpdateJsonFileContent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonFileContent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "update"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileWriteError"
        assert defaultErr.event == "failed update json file content"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonFileContent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonFileContent):
            raise defaultErr
        with self.assertRaises(JsonFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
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
            FailedUpdateJsonFileContent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent(fileAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonFileContent.to_dict()
        createdError = FailedUpdateJsonFileContent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonFileContent)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "update"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileContent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonFileContent.to_json()
        createdError = FailedUpdateJsonFileContent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonFileContent)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileContent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonFileContent.to_bytes()
        createdError = FailedUpdateJsonFileContent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonFileContent)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileContent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateJsonFileContent.set_target_from_file, self.failedUpdateJsonFileContent.set_target_from_instance):
            self.failedUpdateJsonFileContent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileContent.targetId == 55
            assert self.failedUpdateJsonFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileContent.targetClassName == "CustomFile"
            assert self.failedUpdateJsonFileContent.targetClassId == 12
            assert self.failedUpdateJsonFileContent.targetClassCode == 0x120
            assert self.failedUpdateJsonFileContent.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileContent.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonFileContent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedUpdateJsonFileContent.lock()
        assert self.failedUpdateJsonFileContent.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonFileContent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonFileContent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonFileContent.update({
            "targetFileSize": 88,
            "modifiedKeys": ["name", "level"],
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateJsonFileContent.targetFileSize == 88
        assert self.failedUpdateJsonFileContent.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonFileContent.targetFileName == "updated.json"
        assert self.failedUpdateJsonFileContent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonFileContent.targetId == 43
        assert self.failedUpdateJsonFileContent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonFileContent(
            modifiedKeys=["_identity"],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            description="instance of failed update json file content error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json file content error_identity",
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
                FailedUpdateJsonFileContent.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonFileContent.__init_from_json__(instance.to_json()),
                FailedUpdateJsonFileContent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonFileContent, FileEvent)
        assert isinstance(self.failedUpdateJsonFileContent, FileError)
        assert isinstance(self.failedUpdateJsonFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateJsonFileContent, FileOperationError)
        assert isinstance(self.failedUpdateJsonFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateJsonFileContent, FileWriteError)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileOperationError)
        assert isinstance(self.failedUpdateJsonFileContent, JsonFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateJsonFileContent.set_target_from_file, self.failedUpdateJsonFileContent.set_target_from_instance):
            self.failedUpdateJsonFileContent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileContent.targetJsonIsValid == True
            assert self.failedUpdateJsonFileContent.targetJsonRootType == "object"
            assert self.failedUpdateJsonFileContent.targetJsonLength == 2

            checksum = self.failedUpdateJsonFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonFileContent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonFileContent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileContent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonFileContent, attrName, newValue)
            assert getattr(self.failedUpdateJsonFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonFileContent, attrName, badValue)

            assert getattr(self.failedUpdateJsonFileContent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonFileContent, attrName)
            assert getattr(self.failedUpdateJsonFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonFileContent.check_attributes_conformity() == False
            assert self.failedUpdateJsonFileContent.to_dict() == {}
            assert str(self.failedUpdateJsonFileContent) == "class not conform"

            setattr(self.failedUpdateJsonFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonFileContent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonFileContent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonFileContent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonFileContent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedUpdateJsonFileContent.to_dict()
        checksum = self.failedUpdateJsonFileContent.checksum

        assert self.failedUpdateJsonFileContent.update("not_a_dict") == False
        assert self.failedUpdateJsonFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFileContent.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonFileContent.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileContent.checksum == checksum

        with mock.patch.object(JsonFileWriteError, "to_dict", return_value=False):
            assert self.failedUpdateJsonFileContent.to_dict() == {}
        with mock.patch.object(JsonFileWriteError, "from_dict", return_value=False):
            assert self.failedUpdateJsonFileContent.from_dict(data) == False
        with mock.patch.object(JsonFileWriteError, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonFileContent.check_attributes_conformity() == False

        self.failedUpdateJsonFileContent.lock()
        assert self.failedUpdateJsonFileContent.update({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileContent.from_dict(data) == False


    """modifiedKeys tests"""
    def test_modifiedKeys(self):
        assert FailedUpdateJsonFileContent().modifiedKeys == []
        assert self.failedUpdateJsonFileContent.modifiedKeys == ["name", "level"]

        self.failedUpdateJsonFileContent.modifiedKeys = ["level"]
        assert self.failedUpdateJsonFileContent.modifiedKeys == ["level"]
        assert self.failedUpdateJsonFileContent.update({"modifiedKeys": ["name"]}) == True
        assert self.failedUpdateJsonFileContent.to_dict()["modifiedKeys"] == ["name"]
        assert "modifiedKeys: ['name']" in str(self.failedUpdateJsonFileContent)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                FailedUpdateJsonFileContent(modifiedKeys=badValue)
            with self.assertRaises(TypeError):
                self.failedUpdateJsonFileContent.modifiedKeys = badValue

        assert self.failedUpdateJsonFileContent.modifiedKeys == ["name"]
        self.failedUpdateJsonFileContent._modifiedKeys = [1]
        assert self.failedUpdateJsonFileContent.check_modifiedKeys_conformity() == False
        assert self.failedUpdateJsonFileContent.check_attributes_conformity() == False
        assert self.failedUpdateJsonFileContent.to_dict() == {}
        assert str(self.failedUpdateJsonFileContent) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.failedUpdateJsonFileContent.to_dict()

        assert self.failedUpdateJsonFileContent.update("not_a_dict") == False
        assert self.failedUpdateJsonFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFileContent.from_dict("not_a_dict") == False

        self.failedUpdateJsonFileContent.lock()
        assert self.failedUpdateJsonFileContent.update({"modifiedKeys": []}) == False
        assert self.failedUpdateJsonFileContent.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.failedUpdateJsonFileContent.modifiedKeys = []
