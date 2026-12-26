"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedInitializeJsonFile import *

class Test_failedInitializeJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedInitializeJsonFile

            attribute:
                failedInitializeJsonFile: class to test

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
        self.failedInitializeJsonFile = FailedInitializeJsonFile(
            id=1,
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
            eventType="jsonFileLifeCycleError",
            event="failed initialize json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInitializeJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInitializeJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInitializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInitializeJsonFile, FailedInitializeJsonFile)
        assert isinstance(self.failedInitializeJsonFile, FileLifeCycleError)
        assert isinstance(self.failedInitializeJsonFile, ClassLifeCycleError)
        assert isinstance(self.failedInitializeJsonFile, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeJsonFile, ClassError)
        assert isinstance(self.failedInitializeJsonFile, JsonFileError)
        assert isinstance(self.failedInitializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedInitializeJsonFile, ClassEvent)
        assert isinstance(self.failedInitializeJsonFile, Error)
        assert isinstance(self.failedInitializeJsonFile, Event)
        assert isinstance(self.failedInitializeJsonFile, MainClass)
        assert isinstance(self.failedInitializeJsonFile, Exception)

        assert self.failedInitializeJsonFile.id == 1
        assert self.failedInitializeJsonFile.targetId == 42
        assert self.failedInitializeJsonFile.eventType == "jsonFileLifeCycleError"
        assert self.failedInitializeJsonFile.event == "failed initialize json file"
        assert self.failedInitializeJsonFile.eventCode == 500
        assert self.failedInitializeJsonFile.classType == "FailedInitializeJsonFile"
        assert self.failedInitializeJsonFile.className == "FailedInitializeJsonFile"
        assert self.failedInitializeJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInitializeJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileLifeCycleError"
        assert defaultErr.event == "failed initialize json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInitializeJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInitializeJsonFile):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedInitializeJsonFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedInitializeJsonFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInitializeJsonFile.to_dict()
        createdError = FailedInitializeJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInitializeJsonFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeJsonFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInitializeJsonFile.to_json()
        createdError = FailedInitializeJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInitializeJsonFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeJsonFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInitializeJsonFile.to_bytes()
        createdError = FailedInitializeJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInitializeJsonFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeJsonFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedInitializeJsonFile.set_target_from_file, self.failedInitializeJsonFile.set_target_from_instance):
            self.failedInitializeJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedInitializeJsonFile.targetId == 55
            assert self.failedInitializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedInitializeJsonFile.targetClassName == "CustomFile"
            assert self.failedInitializeJsonFile.targetClassId == 12
            assert self.failedInitializeJsonFile.targetClassCode == 0x120
            assert self.failedInitializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedInitializeJsonFile.targetFileName == sourceFile.fileName
            assert self.failedInitializeJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedInitializeJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedInitializeJsonFile.targetId == 55
            assert self.failedInitializeJsonFile.targetFileSize == sourceFile.fileSize

        self.failedInitializeJsonFile.lock()
        assert self.failedInitializeJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedInitializeJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedInitializeJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedInitializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedInitializeJsonFile.update({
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
        assert self.failedInitializeJsonFile.targetFilePath == "data/updated.json"
        assert self.failedInitializeJsonFile.targetFileName == "updated.json"
        assert self.failedInitializeJsonFile.targetFileSize == 88
        assert self.failedInitializeJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedInitializeJsonFile.targetId == 43
        assert self.failedInitializeJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedInitializeJsonFile(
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
            eventType="fileLifeCycleError_identity",
            event="failed initialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInitializeFile_identity",
            description="instance of failed initialize json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInitializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed initialize json file error_identity",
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
                FailedInitializeJsonFile.__init_from_dict__(instance.to_dict()),
                FailedInitializeJsonFile.__init_from_json__(instance.to_json()),
                FailedInitializeJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedInitializeJsonFile, FileEvent)
        assert isinstance(self.failedInitializeJsonFile, FileError)
        assert isinstance(self.failedInitializeJsonFile, FileLifeCycleError)
        assert isinstance(self.failedInitializeJsonFile, FailedInitializeFile)
        assert isinstance(self.failedInitializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedInitializeJsonFile, JsonFileError)
        assert isinstance(self.failedInitializeJsonFile, JsonFileLifeCycleError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedInitializeJsonFile.set_target_from_file, self.failedInitializeJsonFile.set_target_from_instance):
            self.failedInitializeJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedInitializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedInitializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedInitializeJsonFile.targetJsonIsValid == True
            assert self.failedInitializeJsonFile.targetJsonRootType == "object"
            assert self.failedInitializeJsonFile.targetJsonLength == 2

            checksum = self.failedInitializeJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedInitializeJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedInitializeJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedInitializeJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedInitializeJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedInitializeJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedInitializeJsonFile, attrName, newValue)
            assert getattr(self.failedInitializeJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeJsonFile, attrName, badValue)

            assert getattr(self.failedInitializeJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedInitializeJsonFile, attrName)
            assert getattr(self.failedInitializeJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedInitializeJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedInitializeJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedInitializeJsonFile.check_attributes_conformity() == False
            assert self.failedInitializeJsonFile.to_dict() == {}
            assert str(self.failedInitializeJsonFile) == "class not conform"

            setattr(self.failedInitializeJsonFile, f"_{attrName}", goodValue)
            assert self.failedInitializeJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedInitializeJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedInitializeJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedInitializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedInitializeJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedInitializeJsonFile.to_dict()
        checksum = self.failedInitializeJsonFile.checksum

        assert self.failedInitializeJsonFile.update("not_a_dict") == False
        assert self.failedInitializeJsonFile.update({"unknownKey": 1}) == False
        assert self.failedInitializeJsonFile.from_dict("not_a_dict") == False
        assert self.failedInitializeJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedInitializeJsonFile.checksum == checksum

        with mock.patch.object(FailedInitializeFile, "to_dict", return_value=False):
            assert self.failedInitializeJsonFile.to_dict() == {}
        with mock.patch.object(FailedInitializeFile, "from_dict", return_value=False):
            assert self.failedInitializeJsonFile.from_dict(data) == False
        with mock.patch.object(FailedInitializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedInitializeJsonFile.check_attributes_conformity() == False

        self.failedInitializeJsonFile.lock()
        assert self.failedInitializeJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedInitializeJsonFile.from_dict(data) == False
