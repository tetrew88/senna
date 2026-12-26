"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedComputeJsonFileChecksum import *

class Test_failedComputeJsonFileChecksum_u(unittest.TestCase):
    """
        testing class of the FailedComputeJsonFileChecksum

            attribute:
                failedComputeJsonFileChecksum: class to test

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
        self.failedComputeJsonFileChecksum = FailedComputeJsonFileChecksum(
            id=1,
            accessorName="testInspector",
            accessType="checksum",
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
            eventType="jsonFileAccessError",
            event="failed compute json file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedComputeJsonFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedComputeJsonFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedComputeFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedComputeJsonFileChecksum, FailedComputeJsonFileChecksum)
        assert isinstance(self.failedComputeJsonFileChecksum, FileAccessError)
        assert isinstance(self.failedComputeJsonFileChecksum, ClassAccessError)
        assert isinstance(self.failedComputeJsonFileChecksum, ClassAccessEvent)
        assert isinstance(self.failedComputeJsonFileChecksum, ClassError)
        assert isinstance(self.failedComputeJsonFileChecksum, JsonFileError)
        assert isinstance(self.failedComputeJsonFileChecksum, JsonFileEvent)
        assert isinstance(self.failedComputeJsonFileChecksum, ClassEvent)
        assert isinstance(self.failedComputeJsonFileChecksum, Error)
        assert isinstance(self.failedComputeJsonFileChecksum, Event)
        assert isinstance(self.failedComputeJsonFileChecksum, MainClass)
        assert isinstance(self.failedComputeJsonFileChecksum, Exception)

        assert self.failedComputeJsonFileChecksum.id == 1
        assert self.failedComputeJsonFileChecksum.accessorName == "testInspector"
        assert self.failedComputeJsonFileChecksum.accessType == "checksum"
        assert self.failedComputeJsonFileChecksum.targetId == 42
        assert self.failedComputeJsonFileChecksum.eventType == "jsonFileAccessError"
        assert self.failedComputeJsonFileChecksum.event == "failed compute json file checksum"
        assert self.failedComputeJsonFileChecksum.eventCode == 500
        assert self.failedComputeJsonFileChecksum.classType == "FailedComputeJsonFileChecksum"
        assert self.failedComputeJsonFileChecksum.className == "FailedComputeJsonFileChecksum"
        assert self.failedComputeJsonFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedComputeJsonFileChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "checksum"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "failed compute json file checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedComputeJsonFileChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedComputeJsonFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedComputeJsonFileChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedComputeJsonFileChecksum.to_dict()
        createdError = FailedComputeJsonFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedComputeJsonFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "checksum"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedComputeJsonFileChecksum.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedComputeJsonFileChecksum.to_json()
        createdError = FailedComputeJsonFileChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedComputeJsonFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedComputeJsonFileChecksum.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedComputeJsonFileChecksum.to_bytes()
        createdError = FailedComputeJsonFileChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedComputeJsonFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedComputeJsonFileChecksum.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedComputeJsonFileChecksum.set_target_from_file, self.failedComputeJsonFileChecksum.set_target_from_instance):
            self.failedComputeJsonFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedComputeJsonFileChecksum.targetId == 55
            assert self.failedComputeJsonFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedComputeJsonFileChecksum.targetClassName == "CustomFile"
            assert self.failedComputeJsonFileChecksum.targetClassId == 12
            assert self.failedComputeJsonFileChecksum.targetClassCode == 0x120
            assert self.failedComputeJsonFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedComputeJsonFileChecksum.targetFileName == sourceFile.fileName
            assert self.failedComputeJsonFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.failedComputeJsonFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedComputeJsonFileChecksum.targetId == 55
            assert self.failedComputeJsonFileChecksum.targetFileSize == sourceFile.fileSize

        self.failedComputeJsonFileChecksum.lock()
        assert self.failedComputeJsonFileChecksum.set_target_from_file(sourceFile) == False
        assert self.failedComputeJsonFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedComputeJsonFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedComputeJsonFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedComputeJsonFileChecksum.update({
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
        assert self.failedComputeJsonFileChecksum.targetFilePath == "data/updated.json"
        assert self.failedComputeJsonFileChecksum.targetFileName == "updated.json"
        assert self.failedComputeJsonFileChecksum.targetFileSize == 88
        assert self.failedComputeJsonFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedComputeJsonFileChecksum.targetId == 43
        assert self.failedComputeJsonFileChecksum.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedComputeJsonFileChecksum(
            accessorName="_identity",
            accessType="checksum_identity",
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
            eventType="fileAccessError_identity",
            event="failed compute json file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedComputeFileChecksum_identity",
            description="instance of failed compute json file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedComputeFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed compute json file checksum error_identity",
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
                FailedComputeJsonFileChecksum.__init_from_dict__(instance.to_dict()),
                FailedComputeJsonFileChecksum.__init_from_json__(instance.to_json()),
                FailedComputeJsonFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedComputeJsonFileChecksum, FileEvent)
        assert isinstance(self.failedComputeJsonFileChecksum, FileError)
        assert isinstance(self.failedComputeJsonFileChecksum, FileAccessError)
        assert isinstance(self.failedComputeJsonFileChecksum, FailedComputeFileChecksum)
        assert isinstance(self.failedComputeJsonFileChecksum, JsonFileEvent)
        assert isinstance(self.failedComputeJsonFileChecksum, JsonFileError)
        assert isinstance(self.failedComputeJsonFileChecksum, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedComputeJsonFileChecksum.set_target_from_file, self.failedComputeJsonFileChecksum.set_target_from_instance):
            self.failedComputeJsonFileChecksum.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedComputeJsonFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedComputeJsonFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedComputeJsonFileChecksum.targetJsonIsValid == True
            assert self.failedComputeJsonFileChecksum.targetJsonRootType == "object"
            assert self.failedComputeJsonFileChecksum.targetJsonLength == 2

            checksum = self.failedComputeJsonFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedComputeJsonFileChecksum.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedComputeJsonFileChecksum()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedComputeJsonFileChecksum(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedComputeJsonFileChecksum, attrName, newValue)
            assert getattr(self.failedComputeJsonFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedComputeJsonFileChecksum, attrName, badValue)

            assert getattr(self.failedComputeJsonFileChecksum, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedComputeJsonFileChecksum, attrName)
            assert getattr(self.failedComputeJsonFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedComputeJsonFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedComputeJsonFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedComputeJsonFileChecksum.check_attributes_conformity() == False
            assert self.failedComputeJsonFileChecksum.to_dict() == {}
            assert str(self.failedComputeJsonFileChecksum) == "class not conform"

            setattr(self.failedComputeJsonFileChecksum, f"_{attrName}", goodValue)
            assert self.failedComputeJsonFileChecksum.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedComputeJsonFileChecksum.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedComputeJsonFileChecksum.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedComputeJsonFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedComputeJsonFileChecksum
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedComputeJsonFileChecksum.to_dict()
        checksum = self.failedComputeJsonFileChecksum.checksum

        assert self.failedComputeJsonFileChecksum.update("not_a_dict") == False
        assert self.failedComputeJsonFileChecksum.update({"unknownKey": 1}) == False
        assert self.failedComputeJsonFileChecksum.from_dict("not_a_dict") == False
        assert self.failedComputeJsonFileChecksum.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedComputeJsonFileChecksum.checksum == checksum

        with mock.patch.object(FailedComputeFileChecksum, "to_dict", return_value=False):
            assert self.failedComputeJsonFileChecksum.to_dict() == {}
        with mock.patch.object(FailedComputeFileChecksum, "from_dict", return_value=False):
            assert self.failedComputeJsonFileChecksum.from_dict(data) == False
        with mock.patch.object(FailedComputeFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.failedComputeJsonFileChecksum.check_attributes_conformity() == False

        self.failedComputeJsonFileChecksum.lock()
        assert self.failedComputeJsonFileChecksum.update({"targetJsonIsValid": False}) == False
        assert self.failedComputeJsonFileChecksum.from_dict(data) == False
