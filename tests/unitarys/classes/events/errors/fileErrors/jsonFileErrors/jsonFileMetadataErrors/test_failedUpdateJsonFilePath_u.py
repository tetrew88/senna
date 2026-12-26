"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFilePath import *

class Test_failedUpdateJsonFilePath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFilePath

            attribute:
                failedUpdateJsonFilePath: class to test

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
        self.failedUpdateJsonFilePath = FailedUpdateJsonFilePath(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileMetadataError",
            event="failed update json file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonFilePath",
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
        assert isinstance(self.failedUpdateJsonFilePath, FailedUpdateJsonFilePath)
        assert isinstance(self.failedUpdateJsonFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFilePath, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonFilePath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonFilePath, ClassError)
        assert isinstance(self.failedUpdateJsonFilePath, JsonFileError)
        assert isinstance(self.failedUpdateJsonFilePath, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFilePath, ClassEvent)
        assert isinstance(self.failedUpdateJsonFilePath, Error)
        assert isinstance(self.failedUpdateJsonFilePath, Event)
        assert isinstance(self.failedUpdateJsonFilePath, MainClass)
        assert isinstance(self.failedUpdateJsonFilePath, Exception)

        assert self.failedUpdateJsonFilePath.id == 1
        assert self.failedUpdateJsonFilePath.metadataField == "filePath"
        assert self.failedUpdateJsonFilePath.modifiedKeys == ["filePath"]
        assert self.failedUpdateJsonFilePath.targetId == 42
        assert self.failedUpdateJsonFilePath.eventType == "jsonFileMetadataError"
        assert self.failedUpdateJsonFilePath.event == "failed update json file path"
        assert self.failedUpdateJsonFilePath.eventCode == 500
        assert self.failedUpdateJsonFilePath.classType == "FailedUpdateJsonFilePath"
        assert self.failedUpdateJsonFilePath.className == "FailedUpdateJsonFilePath"
        assert self.failedUpdateJsonFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "filePath"
        assert defaultErr.modifiedKeys == ["filePath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileMetadataError"
        assert defaultErr.event == "failed update json file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonFilePath):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonFilePath.to_dict()
        createdError = FailedUpdateJsonFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "filePath"
        assert createdError.modifiedKeys == ["filePath"]
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFilePath.__init_from_dict__({"metadataField": "filePath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonFilePath.to_json()
        createdError = FailedUpdateJsonFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFilePath.__init_from_json__(json.dumps({"metadataField": "filePath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonFilePath.to_bytes()
        createdError = FailedUpdateJsonFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFilePath.__init_from_bytes__(json.dumps({"metadataField": "filePath"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonFilePath.set_target_from_file, self.failedUpdateJsonFilePath.set_target_from_instance):
            self.failedUpdateJsonFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFilePath.targetId == 55
            assert self.failedUpdateJsonFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFilePath.targetClassName == "CustomFile"
            assert self.failedUpdateJsonFilePath.targetClassId == 12
            assert self.failedUpdateJsonFilePath.targetClassCode == 0x120
            assert self.failedUpdateJsonFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFilePath.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonFilePath.targetId == 55
            assert self.failedUpdateJsonFilePath.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonFilePath.lock()
        assert self.failedUpdateJsonFilePath.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonFilePath.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateJsonFilePath.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonFilePath.targetFileName == "updated.json"
        assert self.failedUpdateJsonFilePath.targetFileSize == 88
        assert self.failedUpdateJsonFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonFilePath.targetId == 43
        assert self.failedUpdateJsonFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonFilePath(
            metadataField="filePath_identity",
            modifiedKeys=['description', 'tags'],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed update json file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update json file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json file path error_identity",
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
                FailedUpdateJsonFilePath.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonFilePath.__init_from_json__(instance.to_json()),
                FailedUpdateJsonFilePath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonFilePath, FileEvent)
        assert isinstance(self.failedUpdateJsonFilePath, FileError)
        assert isinstance(self.failedUpdateJsonFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFilePath, FailedUpdateFilePath)
        assert isinstance(self.failedUpdateJsonFilePath, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFilePath, JsonFileError)
        assert isinstance(self.failedUpdateJsonFilePath, JsonFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateJsonFilePath.set_target_from_file, self.failedUpdateJsonFilePath.set_target_from_instance):
            self.failedUpdateJsonFilePath.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFilePath.targetJsonIsValid == True
            assert self.failedUpdateJsonFilePath.targetJsonRootType == "object"
            assert self.failedUpdateJsonFilePath.targetJsonLength == 2

            checksum = self.failedUpdateJsonFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonFilePath.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonFilePath()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFilePath(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonFilePath, attrName, newValue)
            assert getattr(self.failedUpdateJsonFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonFilePath, attrName, badValue)

            assert getattr(self.failedUpdateJsonFilePath, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonFilePath, attrName)
            assert getattr(self.failedUpdateJsonFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonFilePath.check_attributes_conformity() == False
            assert self.failedUpdateJsonFilePath.to_dict() == {}
            assert str(self.failedUpdateJsonFilePath) == "class not conform"

            setattr(self.failedUpdateJsonFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonFilePath.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonFilePath.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonFilePath.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonFilePath
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedUpdateJsonFilePath.to_dict()
        checksum = self.failedUpdateJsonFilePath.checksum

        assert self.failedUpdateJsonFilePath.update("not_a_dict") == False
        assert self.failedUpdateJsonFilePath.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFilePath.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonFilePath.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFilePath.checksum == checksum

        with mock.patch.object(FailedUpdateFilePath, "to_dict", return_value=False):
            assert self.failedUpdateJsonFilePath.to_dict() == {}
        with mock.patch.object(FailedUpdateFilePath, "from_dict", return_value=False):
            assert self.failedUpdateJsonFilePath.from_dict(data) == False
        with mock.patch.object(FailedUpdateFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonFilePath.check_attributes_conformity() == False

        self.failedUpdateJsonFilePath.lock()
        assert self.failedUpdateJsonFilePath.update({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFilePath.from_dict(data) == False
