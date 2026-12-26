"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileIdentity import *

class Test_failedUpdateJsonFileIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileIdentity

            attribute:
                failedUpdateJsonFileIdentity: class to test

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
        self.failedUpdateJsonFileIdentity = FailedUpdateJsonFileIdentity(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="failed update json file identity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonFileIdentity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonFileIdentity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileIdentityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonFileIdentity, FailedUpdateJsonFileIdentity)
        assert isinstance(self.failedUpdateJsonFileIdentity, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonFileIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonFileIdentity, ClassError)
        assert isinstance(self.failedUpdateJsonFileIdentity, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileIdentity, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileIdentity, ClassEvent)
        assert isinstance(self.failedUpdateJsonFileIdentity, Error)
        assert isinstance(self.failedUpdateJsonFileIdentity, Event)
        assert isinstance(self.failedUpdateJsonFileIdentity, MainClass)
        assert isinstance(self.failedUpdateJsonFileIdentity, Exception)

        assert self.failedUpdateJsonFileIdentity.id == 1
        assert self.failedUpdateJsonFileIdentity.metadataField == "identity"
        assert self.failedUpdateJsonFileIdentity.modifiedKeys == ["className", "classCode"]
        assert self.failedUpdateJsonFileIdentity.targetId == 42
        assert self.failedUpdateJsonFileIdentity.eventType == "jsonFileMetadataError"
        assert self.failedUpdateJsonFileIdentity.event == "failed update json file identity"
        assert self.failedUpdateJsonFileIdentity.eventCode == 500
        assert self.failedUpdateJsonFileIdentity.classType == "FailedUpdateJsonFileIdentity"
        assert self.failedUpdateJsonFileIdentity.className == "FailedUpdateJsonFileIdentity"
        assert self.failedUpdateJsonFileIdentity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonFileIdentity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "identity"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileMetadataError"
        assert defaultErr.event == "failed update json file identity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonFileIdentity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonFileIdentity):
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
            FailedUpdateJsonFileIdentity(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonFileIdentity.to_dict()
        createdError = FailedUpdateJsonFileIdentity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "identity"
        assert createdError.modifiedKeys == ["className", "classCode"]
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileIdentity.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonFileIdentity.to_json()
        createdError = FailedUpdateJsonFileIdentity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileIdentity.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonFileIdentity.to_bytes()
        createdError = FailedUpdateJsonFileIdentity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "jsonFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonFileIdentity.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonFileIdentity.set_target_from_file, self.failedUpdateJsonFileIdentity.set_target_from_instance):
            self.failedUpdateJsonFileIdentity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileIdentity.targetId == 55
            assert self.failedUpdateJsonFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileIdentity.targetClassName == "CustomFile"
            assert self.failedUpdateJsonFileIdentity.targetClassId == 12
            assert self.failedUpdateJsonFileIdentity.targetClassCode == 0x120
            assert self.failedUpdateJsonFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileIdentity.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonFileIdentity.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonFileIdentity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonFileIdentity.targetId == 55
            assert self.failedUpdateJsonFileIdentity.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonFileIdentity.lock()
        assert self.failedUpdateJsonFileIdentity.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonFileIdentity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonFileIdentity.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonFileIdentity.update({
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
        assert self.failedUpdateJsonFileIdentity.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonFileIdentity.targetFileName == "updated.json"
        assert self.failedUpdateJsonFileIdentity.targetFileSize == 88
        assert self.failedUpdateJsonFileIdentity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonFileIdentity.targetId == 43
        assert self.failedUpdateJsonFileIdentity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonFileIdentity(
            metadataField="identity_identity",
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
            event="failed update json file identity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileIdentity_identity",
            description="instance of failed update json file identity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileIdentity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json file identity error_identity",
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
                FailedUpdateJsonFileIdentity.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonFileIdentity.__init_from_json__(instance.to_json()),
                FailedUpdateJsonFileIdentity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonFileIdentity, FileEvent)
        assert isinstance(self.failedUpdateJsonFileIdentity, FileError)
        assert isinstance(self.failedUpdateJsonFileIdentity, FileMetadataError)
        assert isinstance(self.failedUpdateJsonFileIdentity, FailedUpdateFileIdentity)
        assert isinstance(self.failedUpdateJsonFileIdentity, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonFileIdentity, JsonFileError)
        assert isinstance(self.failedUpdateJsonFileIdentity, JsonFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateJsonFileIdentity.set_target_from_file, self.failedUpdateJsonFileIdentity.set_target_from_instance):
            self.failedUpdateJsonFileIdentity.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonFileIdentity.targetJsonIsValid == True
            assert self.failedUpdateJsonFileIdentity.targetJsonRootType == "object"
            assert self.failedUpdateJsonFileIdentity.targetJsonLength == 2

            checksum = self.failedUpdateJsonFileIdentity.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonFileIdentity.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonFileIdentity()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonFileIdentity(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonFileIdentity, attrName, newValue)
            assert getattr(self.failedUpdateJsonFileIdentity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonFileIdentity, attrName, badValue)

            assert getattr(self.failedUpdateJsonFileIdentity, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonFileIdentity, attrName)
            assert getattr(self.failedUpdateJsonFileIdentity, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonFileIdentity, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonFileIdentity, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonFileIdentity.check_attributes_conformity() == False
            assert self.failedUpdateJsonFileIdentity.to_dict() == {}
            assert str(self.failedUpdateJsonFileIdentity) == "class not conform"

            setattr(self.failedUpdateJsonFileIdentity, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonFileIdentity.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonFileIdentity.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonFileIdentity.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonFileIdentity
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedUpdateJsonFileIdentity.to_dict()
        checksum = self.failedUpdateJsonFileIdentity.checksum

        assert self.failedUpdateJsonFileIdentity.update("not_a_dict") == False
        assert self.failedUpdateJsonFileIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonFileIdentity.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonFileIdentity.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileIdentity.checksum == checksum

        with mock.patch.object(FailedUpdateFileIdentity, "to_dict", return_value=False):
            assert self.failedUpdateJsonFileIdentity.to_dict() == {}
        with mock.patch.object(FailedUpdateFileIdentity, "from_dict", return_value=False):
            assert self.failedUpdateJsonFileIdentity.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileIdentity, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonFileIdentity.check_attributes_conformity() == False

        self.failedUpdateJsonFileIdentity.lock()
        assert self.failedUpdateJsonFileIdentity.update({"targetJsonIsValid": False}) == False
        assert self.failedUpdateJsonFileIdentity.from_dict(data) == False
