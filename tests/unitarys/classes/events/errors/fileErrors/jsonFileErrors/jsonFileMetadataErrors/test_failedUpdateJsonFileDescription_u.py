"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileDescription import *

class Test_failedUpdateJsonFileDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileDescription

            attribute:
                failedUpdateJsonFileDescription: class to test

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
        self.failedUpdateJsonFileDescription = FailedUpdateJsonFileDescription(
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
            event="failed update json file description",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonFileDescription",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonFileDescription",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileDescriptionTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonFileDescription, FailedUpdateJsonFileDescription)
        assert isinstance(self.failedUpdateJsonFileDescription, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonFileDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonFileDescription, ClassError)
        assert isinstance(self.failedUpdateJsonFileDescription, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileDescription, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileDescription, ClassEvent)
        assert isinstance(self.failedUpdateJsonFileDescription, Error)
        assert isinstance(self.failedUpdateJsonFileDescription, Event)
        assert isinstance(self.failedUpdateJsonFileDescription, MainClass)
        assert isinstance(self.failedUpdateJsonFileDescription, Exception)

        assert self.failedUpdateJsonFileDescription.id == 1
        assert self.failedUpdateJsonFileDescription.metadataField == "description"
        assert self.failedUpdateJsonFileDescription.modifiedKeys == ["description"]
        assert self.failedUpdateJsonFileDescription.targetId == 42
        assert self.failedUpdateJsonFileDescription.eventType == "jsonFileMetadataError"
        assert self.failedUpdateJsonFileDescription.event == "failed update json file description"
        assert self.failedUpdateJsonFileDescription.eventCode == 500
        assert self.failedUpdateJsonFileDescription.classType == "FailedUpdateJsonFileDescription"
        assert self.failedUpdateJsonFileDescription.className == "FailedUpdateJsonFileDescription"
        assert self.failedUpdateJsonFileDescription.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonFileDescription(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "description"
        assert defaultErr.modifiedKeys == ["description"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileMetadataError"
        assert defaultErr.event == "failed update json file description"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonFileDescription"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonFileDescription):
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
            FailedUpdateJsonFileDescription(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonFileDescription.to_dict()
        createdError = FailedUpdateJsonFileDescription.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileDescription.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonFileDescription.to_json()
        createdError = FailedUpdateJsonFileDescription.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileDescription.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonFileDescription.to_bytes()
        createdError = FailedUpdateJsonFileDescription.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileDescription.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonFileDescription.set_target_from_file, self.failedUpdateJsonFileDescription.set_target_from_instance):
            self.failedUpdateJsonFileDescription.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileDescription.targetId == 55
            assert self.failedUpdateJsonFileDescription.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileDescription.targetClassName == "CustomFile"
            assert self.failedUpdateJsonFileDescription.targetClassId == 12
            assert self.failedUpdateJsonFileDescription.targetClassCode == 0x120
            assert self.failedUpdateJsonFileDescription.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileDescription.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonFileDescription.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonFileDescription.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonFileDescription.targetId == 55
            assert self.failedUpdateJsonFileDescription.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonFileDescription.lock()
        assert self.failedUpdateJsonFileDescription.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonFileDescription.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonFileDescription.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonFileDescription(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonFileDescription.update({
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
        assert self.failedUpdateJsonFileDescription.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonFileDescription.targetFileName == "updated.json"
        assert self.failedUpdateJsonFileDescription.targetFileSize == 88
        assert self.failedUpdateJsonFileDescription.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonFileDescription.targetId == 43
        assert self.failedUpdateJsonFileDescription.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonFileDescription(
            metadataField="description_identity",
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
            event="failed update json file description_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileDescription_identity",
            description="instance of failed update json file description error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileDescription_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json file description error_identity",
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
                FailedUpdateJsonFileDescription.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonFileDescription.__init_from_json__(instance.to_json()),
                FailedUpdateJsonFileDescription.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonFileDescription, FileEvent)
        assert isinstance(self.failedUpdateJsonFileDescription, FileError)
        assert isinstance(self.failedUpdateJsonFileDescription, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileDescription, FailedUpdateFileDescription)
        assert isinstance(self.failedUpdateJsonFileDescription, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileDescription, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileDescription, JsonFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateJsonFileDescription.set_target_from_file, self.failedUpdateJsonFileDescription.set_target_from_instance):
            self.failedUpdateJsonFileDescription.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileDescription.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileDescription.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileDescription.targetJsonIsValid == True
            assert self.failedUpdateJsonFileDescription.targetJsonRootType == "object"
            assert self.failedUpdateJsonFileDescription.targetJsonLength == 2

            checksum = self.failedUpdateJsonFileDescription.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonFileDescription.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonFileDescription()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileDescription(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonFileDescription, attrName, newValue)
            assert getattr(self.failedUpdateJsonFileDescription, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonFileDescription, attrName, badValue)

            assert getattr(self.failedUpdateJsonFileDescription, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonFileDescription, attrName)
            assert getattr(self.failedUpdateJsonFileDescription, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonFileDescription, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonFileDescription, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonFileDescription.check_attributes_conformity() == False
            assert self.failedUpdateJsonFileDescription.to_dict() == {}
            assert str(self.failedUpdateJsonFileDescription) == "class not conform"

            setattr(self.failedUpdateJsonFileDescription, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonFileDescription.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonFileDescription.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonFileDescription.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonFileDescription(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonFileDescription
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedUpdateJsonFileDescription.to_dict()
        checksum = self.failedUpdateJsonFileDescription.checksum

        assert self.failedUpdateJsonFileDescription.update("not_a_dict") == False
        assert self.failedUpdateJsonFileDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFileDescription.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonFileDescription.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileDescription.checksum == checksum

        with mock.patch.object(FailedUpdateFileDescription, "to_dict", return_value=False):
            assert self.failedUpdateJsonFileDescription.to_dict() == {}
        with mock.patch.object(FailedUpdateFileDescription, "from_dict", return_value=False):
            assert self.failedUpdateJsonFileDescription.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileDescription, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonFileDescription.check_attributes_conformity() == False

        self.failedUpdateJsonFileDescription.lock()
        assert self.failedUpdateJsonFileDescription.update({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileDescription.from_dict(data) == False
