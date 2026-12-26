"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.jsonFileMetadataError import *

class Test_jsonFileMetadataError_u(unittest.TestCase):
    """
        testing class of the JsonFileMetadataError

            attribute:
                jsonFileMetadataError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileMetadataError = JsonFileMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            event="json file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileMetadataError, JsonFileMetadataError)
        assert isinstance(self.jsonFileMetadataError, ClassMetadataError)
        assert isinstance(self.jsonFileMetadataError, ClassMetadataEvent)
        assert isinstance(self.jsonFileMetadataError, ClassError)
        assert isinstance(self.jsonFileMetadataError, JsonFileError)
        assert isinstance(self.jsonFileMetadataError, JsonFileEvent)
        assert isinstance(self.jsonFileMetadataError, ClassEvent)
        assert isinstance(self.jsonFileMetadataError, Error)
        assert isinstance(self.jsonFileMetadataError, Event)
        assert isinstance(self.jsonFileMetadataError, MainClass)
        assert isinstance(self.jsonFileMetadataError, Exception)

        assert self.jsonFileMetadataError.id == 1
        assert self.jsonFileMetadataError.metadataField == "description"
        assert self.jsonFileMetadataError.modifiedKeys == ["description"]
        assert self.jsonFileMetadataError.targetId == 42
        assert self.jsonFileMetadataError.eventType == "jsonFileMetadataError"
        assert self.jsonFileMetadataError.event == "json file metadata error"
        assert self.jsonFileMetadataError.eventCode == 500
        assert self.jsonFileMetadataError.classType == "JsonFileMetadataError"
        assert self.jsonFileMetadataError.className == "JsonFileMetadataError"
        assert self.jsonFileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileMetadataError"
        assert defaultErr.event == "json file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileMetadataError):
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
            JsonFileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileMetadataError.to_dict()
        createdError = JsonFileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileMetadataError.to_json()
        createdError = JsonFileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileMetadataError.to_bytes()
        createdError = JsonFileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileMetadataError.set_target_from_file, self.jsonFileMetadataError.set_target_from_instance):
            self.jsonFileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMetadataError.targetId == 55
            assert self.jsonFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMetadataError.targetClassName == "CustomFile"
            assert self.jsonFileMetadataError.targetClassId == 12
            assert self.jsonFileMetadataError.targetClassCode == 0x120
            assert self.jsonFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.jsonFileMetadataError.targetFileName == sourceFile.fileName
            assert self.jsonFileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileMetadataError.targetId == 55
            assert self.jsonFileMetadataError.targetFileSize == sourceFile.fileSize

        self.jsonFileMetadataError.lock()
        assert self.jsonFileMetadataError.set_target_from_file(sourceFile) == False
        assert self.jsonFileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileMetadataError.update({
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
        assert self.jsonFileMetadataError.targetFilePath == "data/updated.json"
        assert self.jsonFileMetadataError.targetFileName == "updated.json"
        assert self.jsonFileMetadataError.targetFileSize == 88
        assert self.jsonFileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileMetadataError.targetId == 43
        assert self.jsonFileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileMetadataError, attrName, new=badValue):
                assert self.jsonFileMetadataError.check_attributes_conformity() == False
                assert self.jsonFileMetadataError.to_dict() == {}
                assert str(self.jsonFileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileMetadataError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonFileMetadataError.to_dict()
        checksum = self.jsonFileMetadataError.checksum

        assert self.jsonFileMetadataError.update(False) == False
        assert self.jsonFileMetadataError.update({"unknownOnly": 123}) == False
        assert self.jsonFileMetadataError.from_dict(False) == False
        assert self.jsonFileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(FileMetadataError, 'from_dict', return_value=False):
            assert self.jsonFileMetadataError.from_dict(data) == False

        with patch.object(FileMetadataError, 'to_dict', return_value=False):
            assert self.jsonFileMetadataError.to_dict() == {}

        assert self.jsonFileMetadataError.checksum == checksum

        self.jsonFileMetadataError.lock()
        checksum = self.jsonFileMetadataError.checksum
        assert self.jsonFileMetadataError.update({"targetFileSize": 999}) == False
        assert self.jsonFileMetadataError.from_dict(data) == False
        assert self.jsonFileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileMetadataError(
            metadataField="_identity",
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
            event="json file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of json file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file metadata error of the core_identity",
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
                JsonFileMetadataError.__init_from_dict__(instance.to_dict()),
                JsonFileMetadataError.__init_from_json__(instance.to_json()),
                JsonFileMetadataError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileMetadataError, FileEvent)
        assert isinstance(self.jsonFileMetadataError, FileError)
        assert isinstance(self.jsonFileMetadataError, FileMetadataError)
        assert isinstance(self.jsonFileMetadataError, JsonFileEvent)
        assert isinstance(self.jsonFileMetadataError, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileMetadataError.set_target_from_file, self.jsonFileMetadataError.set_target_from_instance):
            self.jsonFileMetadataError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.jsonFileMetadataError.targetJsonIsValid == True
            assert self.jsonFileMetadataError.targetJsonRootType == "object"
            assert self.jsonFileMetadataError.targetJsonLength == 2

            checksum = self.jsonFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileMetadataError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileMetadataError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileMetadataError, attrName, newValue)
            assert getattr(self.jsonFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileMetadataError, attrName, badValue)

            assert getattr(self.jsonFileMetadataError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileMetadataError, attrName)
            assert getattr(self.jsonFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileMetadataError.check_attributes_conformity() == False
            assert self.jsonFileMetadataError.to_dict() == {}
            assert str(self.jsonFileMetadataError) == "class not conform"

            setattr(self.jsonFileMetadataError, f"_{attrName}", goodValue)
            assert self.jsonFileMetadataError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileMetadataError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileMetadataError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileMetadataError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileMetadataError.to_dict()
        checksum = self.jsonFileMetadataError.checksum

        assert self.jsonFileMetadataError.update("not_a_dict") == False
        assert self.jsonFileMetadataError.update({"unknownKey": 1}) == False
        assert self.jsonFileMetadataError.from_dict("not_a_dict") == False
        assert self.jsonFileMetadataError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileMetadataError.checksum == checksum

        with mock.patch.object(FileMetadataError, "to_dict", return_value=False):
            assert self.jsonFileMetadataError.to_dict() == {}
        with mock.patch.object(FileMetadataError, "from_dict", return_value=False):
            assert self.jsonFileMetadataError.from_dict(data) == False
        with mock.patch.object(FileMetadataError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileMetadataError.check_attributes_conformity() == False

        self.jsonFileMetadataError.lock()
        assert self.jsonFileMetadataError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileMetadataError.from_dict(data) == False
