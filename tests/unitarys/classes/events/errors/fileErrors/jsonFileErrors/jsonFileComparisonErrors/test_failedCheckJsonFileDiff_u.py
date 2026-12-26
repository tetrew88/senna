"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileDiff import *

class Test_failedCheckJsonFileDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileDiff

            attribute:
                failedCheckJsonFileDiff: class to test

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
        self.failedCheckJsonFileDiff = FailedCheckJsonFileDiff(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="jsonFileComparisonError",
            event="failed check json file diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonFileDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonFileDiff",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileDiffTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonFileDiff, FailedCheckJsonFileDiff)
        assert isinstance(self.failedCheckJsonFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckJsonFileDiff, ClassComparisonError)
        assert isinstance(self.failedCheckJsonFileDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckJsonFileDiff, ClassError)
        assert isinstance(self.failedCheckJsonFileDiff, JsonFileError)
        assert isinstance(self.failedCheckJsonFileDiff, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileDiff, ClassEvent)
        assert isinstance(self.failedCheckJsonFileDiff, Error)
        assert isinstance(self.failedCheckJsonFileDiff, Event)
        assert isinstance(self.failedCheckJsonFileDiff, MainClass)
        assert isinstance(self.failedCheckJsonFileDiff, Exception)

        assert self.failedCheckJsonFileDiff.id == 1
        assert self.failedCheckJsonFileDiff.comparedId == 99
        assert self.failedCheckJsonFileDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckJsonFileDiff.targetId == 42
        assert self.failedCheckJsonFileDiff.eventType == "jsonFileComparisonError"
        assert self.failedCheckJsonFileDiff.event == "failed check json file diff"
        assert self.failedCheckJsonFileDiff.eventCode == 500
        assert self.failedCheckJsonFileDiff.classType == "FailedCheckJsonFileDiff"
        assert self.failedCheckJsonFileDiff.className == "FailedCheckJsonFileDiff"
        assert self.failedCheckJsonFileDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonFileDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileComparisonError"
        assert defaultErr.event == "failed check json file diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonFileDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonFileDiff):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            FailedCheckJsonFileDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonFileDiff.to_dict()
        createdError = FailedCheckJsonFileDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonFileDiff.to_json()
        createdError = FailedCheckJsonFileDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonFileDiff.to_bytes()
        createdError = FailedCheckJsonFileDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonFileDiff.set_target_from_file, self.failedCheckJsonFileDiff.set_target_from_instance):
            self.failedCheckJsonFileDiff.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileDiff.targetId == 55
            assert self.failedCheckJsonFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileDiff.targetClassName == "CustomFile"
            assert self.failedCheckJsonFileDiff.targetClassId == 12
            assert self.failedCheckJsonFileDiff.targetClassCode == 0x120
            assert self.failedCheckJsonFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileDiff.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonFileDiff.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonFileDiff.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonFileDiff.targetId == 55
            assert self.failedCheckJsonFileDiff.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonFileDiff.lock()
        assert self.failedCheckJsonFileDiff.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonFileDiff.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonFileDiff.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonFileDiff.update({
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
        assert self.failedCheckJsonFileDiff.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonFileDiff.targetFileName == "updated.json"
        assert self.failedCheckJsonFileDiff.targetFileSize == 88
        assert self.failedCheckJsonFileDiff.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonFileDiff.targetId == 43
        assert self.failedCheckJsonFileDiff.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonFileDiff(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="failed check json file diff_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileDiff_identity",
            description="instance of failed check json file diff error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileDiff_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json file diff error_identity",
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
                FailedCheckJsonFileDiff.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonFileDiff.__init_from_json__(instance.to_json()),
                FailedCheckJsonFileDiff.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonFileDiff, FileEvent)
        assert isinstance(self.failedCheckJsonFileDiff, FileError)
        assert isinstance(self.failedCheckJsonFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckJsonFileDiff, FailedCheckFileDiff)
        assert isinstance(self.failedCheckJsonFileDiff, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileDiff, JsonFileError)
        assert isinstance(self.failedCheckJsonFileDiff, JsonFileComparisonError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckJsonFileDiff.set_target_from_file, self.failedCheckJsonFileDiff.set_target_from_instance):
            self.failedCheckJsonFileDiff.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileDiff.targetJsonIsValid == True
            assert self.failedCheckJsonFileDiff.targetJsonRootType == "object"
            assert self.failedCheckJsonFileDiff.targetJsonLength == 2

            checksum = self.failedCheckJsonFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonFileDiff.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonFileDiff()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileDiff(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonFileDiff, attrName, newValue)
            assert getattr(self.failedCheckJsonFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonFileDiff, attrName, badValue)

            assert getattr(self.failedCheckJsonFileDiff, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonFileDiff, attrName)
            assert getattr(self.failedCheckJsonFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonFileDiff.check_attributes_conformity() == False
            assert self.failedCheckJsonFileDiff.to_dict() == {}
            assert str(self.failedCheckJsonFileDiff) == "class not conform"

            setattr(self.failedCheckJsonFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckJsonFileDiff.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonFileDiff.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonFileDiff.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonFileDiff
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedCheckJsonFileDiff.to_dict()
        checksum = self.failedCheckJsonFileDiff.checksum

        assert self.failedCheckJsonFileDiff.update("not_a_dict") == False
        assert self.failedCheckJsonFileDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonFileDiff.from_dict("not_a_dict") == False
        assert self.failedCheckJsonFileDiff.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonFileDiff.checksum == checksum

        with mock.patch.object(FailedCheckFileDiff, "to_dict", return_value=False):
            assert self.failedCheckJsonFileDiff.to_dict() == {}
        with mock.patch.object(FailedCheckFileDiff, "from_dict", return_value=False):
            assert self.failedCheckJsonFileDiff.from_dict(data) == False
        with mock.patch.object(FailedCheckFileDiff, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonFileDiff.check_attributes_conformity() == False

        self.failedCheckJsonFileDiff.lock()
        assert self.failedCheckJsonFileDiff.update({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonFileDiff.from_dict(data) == False
