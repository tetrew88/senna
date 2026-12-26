"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedAddJsonFileTag import *

class Test_failedAddJsonFileTag_u(unittest.TestCase):
    """
        testing class of the FailedAddJsonFileTag

            attribute:
                failedAddJsonFileTag: class to test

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
        self.failedAddJsonFileTag = FailedAddJsonFileTag(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="jsonFileTagsError",
            event="failed add json file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddJsonFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddJsonFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddJsonFileTag, FailedAddJsonFileTag)
        assert isinstance(self.failedAddJsonFileTag, FileTagsError)
        assert isinstance(self.failedAddJsonFileTag, ClassTagsError)
        assert isinstance(self.failedAddJsonFileTag, ClassTagsEvent)
        assert isinstance(self.failedAddJsonFileTag, ClassError)
        assert isinstance(self.failedAddJsonFileTag, JsonFileError)
        assert isinstance(self.failedAddJsonFileTag, JsonFileEvent)
        assert isinstance(self.failedAddJsonFileTag, ClassEvent)
        assert isinstance(self.failedAddJsonFileTag, Error)
        assert isinstance(self.failedAddJsonFileTag, Event)
        assert isinstance(self.failedAddJsonFileTag, MainClass)
        assert isinstance(self.failedAddJsonFileTag, Exception)

        assert self.failedAddJsonFileTag.id == 1
        assert self.failedAddJsonFileTag.tagAction == "add"
        assert self.failedAddJsonFileTag.targetTag == "critical"
        assert self.failedAddJsonFileTag.targetId == 42
        assert self.failedAddJsonFileTag.eventType == "jsonFileTagsError"
        assert self.failedAddJsonFileTag.event == "failed add json file tag"
        assert self.failedAddJsonFileTag.eventCode == 500
        assert self.failedAddJsonFileTag.classType == "FailedAddJsonFileTag"
        assert self.failedAddJsonFileTag.className == "FailedAddJsonFileTag"
        assert self.failedAddJsonFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddJsonFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileTagsError"
        assert defaultErr.event == "failed add json file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddJsonFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddJsonFileTag):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            FailedAddJsonFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddJsonFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddJsonFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddJsonFileTag.to_dict()
        createdError = FailedAddJsonFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddJsonFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonFileTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddJsonFileTag.to_json()
        createdError = FailedAddJsonFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddJsonFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonFileTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddJsonFileTag.to_bytes()
        createdError = FailedAddJsonFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddJsonFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonFileTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddJsonFileTag.set_target_from_file, self.failedAddJsonFileTag.set_target_from_instance):
            self.failedAddJsonFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAddJsonFileTag.targetId == 55
            assert self.failedAddJsonFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddJsonFileTag.targetClassName == "CustomFile"
            assert self.failedAddJsonFileTag.targetClassId == 12
            assert self.failedAddJsonFileTag.targetClassCode == 0x120
            assert self.failedAddJsonFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddJsonFileTag.targetFileName == sourceFile.fileName
            assert self.failedAddJsonFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedAddJsonFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAddJsonFileTag.targetId == 55
            assert self.failedAddJsonFileTag.targetFileSize == sourceFile.fileSize

        self.failedAddJsonFileTag.lock()
        assert self.failedAddJsonFileTag.set_target_from_file(sourceFile) == False
        assert self.failedAddJsonFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAddJsonFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAddJsonFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAddJsonFileTag.update({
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
        assert self.failedAddJsonFileTag.targetFilePath == "data/updated.json"
        assert self.failedAddJsonFileTag.targetFileName == "updated.json"
        assert self.failedAddJsonFileTag.targetFileSize == 88
        assert self.failedAddJsonFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAddJsonFileTag.targetId == 43
        assert self.failedAddJsonFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddJsonFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            eventType="fileTagsError_identity",
            event="failed add json file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add json file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add json file tag error_identity",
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
                FailedAddJsonFileTag.__init_from_dict__(instance.to_dict()),
                FailedAddJsonFileTag.__init_from_json__(instance.to_json()),
                FailedAddJsonFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAddJsonFileTag, FileEvent)
        assert isinstance(self.failedAddJsonFileTag, FileError)
        assert isinstance(self.failedAddJsonFileTag, FileTagsError)
        assert isinstance(self.failedAddJsonFileTag, FailedAddFileTag)
        assert isinstance(self.failedAddJsonFileTag, JsonFileEvent)
        assert isinstance(self.failedAddJsonFileTag, JsonFileError)
        assert isinstance(self.failedAddJsonFileTag, JsonFileTagsError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedAddJsonFileTag.set_target_from_file, self.failedAddJsonFileTag.set_target_from_instance):
            self.failedAddJsonFileTag.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedAddJsonFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddJsonFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddJsonFileTag.targetJsonIsValid == True
            assert self.failedAddJsonFileTag.targetJsonRootType == "object"
            assert self.failedAddJsonFileTag.targetJsonLength == 2

            checksum = self.failedAddJsonFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddJsonFileTag.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedAddJsonFileTag()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedAddJsonFileTag(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddJsonFileTag(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedAddJsonFileTag(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedAddJsonFileTag, attrName, newValue)
            assert getattr(self.failedAddJsonFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddJsonFileTag, attrName, badValue)

            assert getattr(self.failedAddJsonFileTag, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedAddJsonFileTag, attrName)
            assert getattr(self.failedAddJsonFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddJsonFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddJsonFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddJsonFileTag.check_attributes_conformity() == False
            assert self.failedAddJsonFileTag.to_dict() == {}
            assert str(self.failedAddJsonFileTag) == "class not conform"

            setattr(self.failedAddJsonFileTag, f"_{attrName}", goodValue)
            assert self.failedAddJsonFileTag.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedAddJsonFileTag.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedAddJsonFileTag.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedAddJsonFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddJsonFileTag
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedAddJsonFileTag.to_dict()
        checksum = self.failedAddJsonFileTag.checksum

        assert self.failedAddJsonFileTag.update("not_a_dict") == False
        assert self.failedAddJsonFileTag.update({"unknownKey": 1}) == False
        assert self.failedAddJsonFileTag.from_dict("not_a_dict") == False
        assert self.failedAddJsonFileTag.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedAddJsonFileTag.checksum == checksum

        with mock.patch.object(FailedAddFileTag, "to_dict", return_value=False):
            assert self.failedAddJsonFileTag.to_dict() == {}
        with mock.patch.object(FailedAddFileTag, "from_dict", return_value=False):
            assert self.failedAddJsonFileTag.from_dict(data) == False
        with mock.patch.object(FailedAddFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedAddJsonFileTag.check_attributes_conformity() == False

        self.failedAddJsonFileTag.lock()
        assert self.failedAddJsonFileTag.update({"targetJsonIsValid": False}) == False
        assert self.failedAddJsonFileTag.from_dict(data) == False
