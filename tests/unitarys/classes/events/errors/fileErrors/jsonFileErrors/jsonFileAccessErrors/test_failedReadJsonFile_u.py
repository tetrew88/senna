"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedReadJsonFile import *

class Test_failedReadJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedReadJsonFile

            attribute:
                failedReadJsonFile: class to test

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
        self.failedReadJsonFile = FailedReadJsonFile(
            id=1,
            accessorName="testInspector",
            accessType="read",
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
            event="failed read json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedReadJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedReadJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedReadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedReadJsonFile, FailedReadJsonFile)
        assert isinstance(self.failedReadJsonFile, FileAccessError)
        assert isinstance(self.failedReadJsonFile, ClassAccessError)
        assert isinstance(self.failedReadJsonFile, ClassAccessEvent)
        assert isinstance(self.failedReadJsonFile, ClassError)
        assert isinstance(self.failedReadJsonFile, JsonFileError)
        assert isinstance(self.failedReadJsonFile, JsonFileEvent)
        assert isinstance(self.failedReadJsonFile, ClassEvent)
        assert isinstance(self.failedReadJsonFile, Error)
        assert isinstance(self.failedReadJsonFile, Event)
        assert isinstance(self.failedReadJsonFile, MainClass)
        assert isinstance(self.failedReadJsonFile, Exception)

        assert self.failedReadJsonFile.id == 1
        assert self.failedReadJsonFile.accessorName == "testInspector"
        assert self.failedReadJsonFile.accessType == "read"
        assert self.failedReadJsonFile.targetId == 42
        assert self.failedReadJsonFile.eventType == "jsonFileAccessError"
        assert self.failedReadJsonFile.event == "failed read json file"
        assert self.failedReadJsonFile.eventCode == 500
        assert self.failedReadJsonFile.classType == "FailedReadJsonFile"
        assert self.failedReadJsonFile.className == "FailedReadJsonFile"
        assert self.failedReadJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedReadJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "failed read json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedReadJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedReadJsonFile):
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
            FailedReadJsonFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedReadJsonFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedReadJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedReadJsonFile.to_dict()
        createdError = FailedReadJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedReadJsonFile)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "read"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedReadJsonFile.to_json()
        createdError = FailedReadJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedReadJsonFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedReadJsonFile.to_bytes()
        createdError = FailedReadJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedReadJsonFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedReadJsonFile.set_target_from_file, self.failedReadJsonFile.set_target_from_instance):
            self.failedReadJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedReadJsonFile.targetId == 55
            assert self.failedReadJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadJsonFile.targetClassName == "CustomFile"
            assert self.failedReadJsonFile.targetClassId == 12
            assert self.failedReadJsonFile.targetClassCode == 0x120
            assert self.failedReadJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedReadJsonFile.targetFileName == sourceFile.fileName
            assert self.failedReadJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedReadJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedReadJsonFile.targetId == 55
            assert self.failedReadJsonFile.targetFileSize == sourceFile.fileSize

        self.failedReadJsonFile.lock()
        assert self.failedReadJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedReadJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedReadJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedReadJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedReadJsonFile.update({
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
        assert self.failedReadJsonFile.targetFilePath == "data/updated.json"
        assert self.failedReadJsonFile.targetFileName == "updated.json"
        assert self.failedReadJsonFile.targetFileSize == 88
        assert self.failedReadJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedReadJsonFile.targetId == 43
        assert self.failedReadJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedReadJsonFile(
            accessorName="_identity",
            accessType="read_identity",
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
            event="failed read file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedReadFile_identity",
            description="instance of failed read json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedReadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed read json file error_identity",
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
                FailedReadJsonFile.__init_from_dict__(instance.to_dict()),
                FailedReadJsonFile.__init_from_json__(instance.to_json()),
                FailedReadJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedReadJsonFile, FileEvent)
        assert isinstance(self.failedReadJsonFile, FileError)
        assert isinstance(self.failedReadJsonFile, FileAccessError)
        assert isinstance(self.failedReadJsonFile, FailedReadFile)
        assert isinstance(self.failedReadJsonFile, JsonFileEvent)
        assert isinstance(self.failedReadJsonFile, JsonFileError)
        assert isinstance(self.failedReadJsonFile, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedReadJsonFile.set_target_from_file, self.failedReadJsonFile.set_target_from_instance):
            self.failedReadJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedReadJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedReadJsonFile.targetJsonIsValid == True
            assert self.failedReadJsonFile.targetJsonRootType == "object"
            assert self.failedReadJsonFile.targetJsonLength == 2

            checksum = self.failedReadJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedReadJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedReadJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedReadJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedReadJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedReadJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedReadJsonFile, attrName, newValue)
            assert getattr(self.failedReadJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedReadJsonFile, attrName, badValue)

            assert getattr(self.failedReadJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedReadJsonFile, attrName)
            assert getattr(self.failedReadJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedReadJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedReadJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedReadJsonFile.check_attributes_conformity() == False
            assert self.failedReadJsonFile.to_dict() == {}
            assert str(self.failedReadJsonFile) == "class not conform"

            setattr(self.failedReadJsonFile, f"_{attrName}", goodValue)
            assert self.failedReadJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedReadJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedReadJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedReadJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedReadJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedReadJsonFile.to_dict()
        checksum = self.failedReadJsonFile.checksum

        assert self.failedReadJsonFile.update("not_a_dict") == False
        assert self.failedReadJsonFile.update({"unknownKey": 1}) == False
        assert self.failedReadJsonFile.from_dict("not_a_dict") == False
        assert self.failedReadJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedReadJsonFile.checksum == checksum

        with mock.patch.object(FailedReadFile, "to_dict", return_value=False):
            assert self.failedReadJsonFile.to_dict() == {}
        with mock.patch.object(FailedReadFile, "from_dict", return_value=False):
            assert self.failedReadJsonFile.from_dict(data) == False
        with mock.patch.object(FailedReadFile, "check_attributes_conformity", return_value=False):
            assert self.failedReadJsonFile.check_attributes_conformity() == False

        self.failedReadJsonFile.lock()
        assert self.failedReadJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedReadJsonFile.from_dict(data) == False
