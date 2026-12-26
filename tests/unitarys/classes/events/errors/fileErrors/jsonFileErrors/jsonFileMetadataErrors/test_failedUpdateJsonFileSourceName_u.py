"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileSourceName import *

class Test_failedUpdateJsonFileSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileSourceName

            attribute:
                failedUpdateJsonFileSourceName: class to test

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
        self.failedUpdateJsonFileSourceName = FailedUpdateJsonFileSourceName(
            id=1,
            metadataField="sourceName",
            modifiedKeys=["sourceName"],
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
            event="failed update json file source name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonFileSourceName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonFileSourceName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileSourceNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonFileSourceName, FailedUpdateJsonFileSourceName)
        assert isinstance(self.failedUpdateJsonFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonFileSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonFileSourceName, ClassError)
        assert isinstance(self.failedUpdateJsonFileSourceName, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileSourceName, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileSourceName, ClassEvent)
        assert isinstance(self.failedUpdateJsonFileSourceName, Error)
        assert isinstance(self.failedUpdateJsonFileSourceName, Event)
        assert isinstance(self.failedUpdateJsonFileSourceName, MainClass)
        assert isinstance(self.failedUpdateJsonFileSourceName, Exception)

        assert self.failedUpdateJsonFileSourceName.id == 1
        assert self.failedUpdateJsonFileSourceName.metadataField == "sourceName"
        assert self.failedUpdateJsonFileSourceName.modifiedKeys == ["sourceName"]
        assert self.failedUpdateJsonFileSourceName.targetId == 42
        assert self.failedUpdateJsonFileSourceName.eventType == "jsonFileMetadataError"
        assert self.failedUpdateJsonFileSourceName.event == "failed update json file source name"
        assert self.failedUpdateJsonFileSourceName.eventCode == 500
        assert self.failedUpdateJsonFileSourceName.classType == "FailedUpdateJsonFileSourceName"
        assert self.failedUpdateJsonFileSourceName.className == "FailedUpdateJsonFileSourceName"
        assert self.failedUpdateJsonFileSourceName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonFileSourceName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "sourceName"
        assert defaultErr.modifiedKeys == ["sourceName"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileMetadataError"
        assert defaultErr.event == "failed update json file source name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonFileSourceName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonFileSourceName):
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
            FailedUpdateJsonFileSourceName(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonFileSourceName.to_dict()
        createdError = FailedUpdateJsonFileSourceName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "sourceName"
        assert createdError.modifiedKeys == ["sourceName"]
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileSourceName.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonFileSourceName.to_json()
        createdError = FailedUpdateJsonFileSourceName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileSourceName.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonFileSourceName.to_bytes()
        createdError = FailedUpdateJsonFileSourceName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileSourceName.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonFileSourceName.set_target_from_file, self.failedUpdateJsonFileSourceName.set_target_from_instance):
            self.failedUpdateJsonFileSourceName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileSourceName.targetId == 55
            assert self.failedUpdateJsonFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileSourceName.targetClassName == "CustomFile"
            assert self.failedUpdateJsonFileSourceName.targetClassId == 12
            assert self.failedUpdateJsonFileSourceName.targetClassCode == 0x120
            assert self.failedUpdateJsonFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileSourceName.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonFileSourceName.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonFileSourceName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonFileSourceName.targetId == 55
            assert self.failedUpdateJsonFileSourceName.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonFileSourceName.lock()
        assert self.failedUpdateJsonFileSourceName.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonFileSourceName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonFileSourceName.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonFileSourceName.update({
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
        assert self.failedUpdateJsonFileSourceName.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonFileSourceName.targetFileName == "updated.json"
        assert self.failedUpdateJsonFileSourceName.targetFileSize == 88
        assert self.failedUpdateJsonFileSourceName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonFileSourceName.targetId == 43
        assert self.failedUpdateJsonFileSourceName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonFileSourceName(
            metadataField="sourceName_identity",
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
            event="failed update json file source name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileSourceName_identity",
            description="instance of failed update json file source name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileSourceName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json file source name error_identity",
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
                FailedUpdateJsonFileSourceName.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonFileSourceName.__init_from_json__(instance.to_json()),
                FailedUpdateJsonFileSourceName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonFileSourceName, FileEvent)
        assert isinstance(self.failedUpdateJsonFileSourceName, FileError)
        assert isinstance(self.failedUpdateJsonFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileSourceName, FailedUpdateFileSourceName)
        assert isinstance(self.failedUpdateJsonFileSourceName, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileSourceName, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileSourceName, JsonFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateJsonFileSourceName.set_target_from_file, self.failedUpdateJsonFileSourceName.set_target_from_instance):
            self.failedUpdateJsonFileSourceName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileSourceName.targetJsonIsValid == True
            assert self.failedUpdateJsonFileSourceName.targetJsonRootType == "object"
            assert self.failedUpdateJsonFileSourceName.targetJsonLength == 2

            checksum = self.failedUpdateJsonFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonFileSourceName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonFileSourceName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileSourceName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateJsonFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateJsonFileSourceName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonFileSourceName, attrName)
            assert getattr(self.failedUpdateJsonFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateJsonFileSourceName.to_dict() == {}
            assert str(self.failedUpdateJsonFileSourceName) == "class not conform"

            setattr(self.failedUpdateJsonFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonFileSourceName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonFileSourceName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonFileSourceName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonFileSourceName
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedUpdateJsonFileSourceName.to_dict()
        checksum = self.failedUpdateJsonFileSourceName.checksum

        assert self.failedUpdateJsonFileSourceName.update("not_a_dict") == False
        assert self.failedUpdateJsonFileSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFileSourceName.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonFileSourceName.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileSourceName.checksum == checksum

        with mock.patch.object(FailedUpdateFileSourceName, "to_dict", return_value=False):
            assert self.failedUpdateJsonFileSourceName.to_dict() == {}
        with mock.patch.object(FailedUpdateFileSourceName, "from_dict", return_value=False):
            assert self.failedUpdateJsonFileSourceName.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileSourceName, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonFileSourceName.check_attributes_conformity() == False

        self.failedUpdateJsonFileSourceName.lock()
        assert self.failedUpdateJsonFileSourceName.update({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileSourceName.from_dict(data) == False
