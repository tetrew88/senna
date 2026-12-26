"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileCreationDatetime import *

class Test_failedGetJsonFileCreationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonFileCreationDatetime

            attribute:
                failedGetJsonFileCreationDatetime: class to test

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
        self.failedGetJsonFileCreationDatetime = FailedGetJsonFileCreationDatetime(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="jsonFileInformationError",
            event="failed get json file creation datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonFileCreationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonFileCreationDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileCreationDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonFileCreationDatetime, FailedGetJsonFileCreationDatetime)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, ClassAccessError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetJsonFileCreationDatetime, ClassError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileEvent)
        assert isinstance(self.failedGetJsonFileCreationDatetime, ClassEvent)
        assert isinstance(self.failedGetJsonFileCreationDatetime, Error)
        assert isinstance(self.failedGetJsonFileCreationDatetime, Event)
        assert isinstance(self.failedGetJsonFileCreationDatetime, MainClass)
        assert isinstance(self.failedGetJsonFileCreationDatetime, Exception)

        assert self.failedGetJsonFileCreationDatetime.id == 1
        assert self.failedGetJsonFileCreationDatetime.accessorName == "testAccessor"
        assert self.failedGetJsonFileCreationDatetime.accessType == "get"
        assert self.failedGetJsonFileCreationDatetime.targetId == 42
        assert self.failedGetJsonFileCreationDatetime.eventType == "jsonFileInformationError"
        assert self.failedGetJsonFileCreationDatetime.event == "failed get json file creation datetime"
        assert self.failedGetJsonFileCreationDatetime.eventCode == 500
        assert self.failedGetJsonFileCreationDatetime.classType == "FailedGetJsonFileCreationDatetime"
        assert self.failedGetJsonFileCreationDatetime.className == "FailedGetJsonFileCreationDatetime"
        assert self.failedGetJsonFileCreationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonFileCreationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileInformationError"
        assert defaultErr.event == "failed get json file creation datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonFileCreationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonFileCreationDatetime):
            raise defaultErr
        with self.assertRaises(FileInformationError):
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
            FailedGetJsonFileCreationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonFileCreationDatetime.to_dict()
        createdError = FailedGetJsonFileCreationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileCreationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonFileCreationDatetime.to_json()
        createdError = FailedGetJsonFileCreationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileCreationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonFileCreationDatetime.to_bytes()
        createdError = FailedGetJsonFileCreationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileCreationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonFileCreationDatetime.set_target_from_file, self.failedGetJsonFileCreationDatetime.set_target_from_instance):
            self.failedGetJsonFileCreationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFileCreationDatetime.targetId == 55
            assert self.failedGetJsonFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFileCreationDatetime.targetClassName == "CustomFile"
            assert self.failedGetJsonFileCreationDatetime.targetClassId == 12
            assert self.failedGetJsonFileCreationDatetime.targetClassCode == 0x120
            assert self.failedGetJsonFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFileCreationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetJsonFileCreationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonFileCreationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonFileCreationDatetime.targetId == 55
            assert self.failedGetJsonFileCreationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetJsonFileCreationDatetime.lock()
        assert self.failedGetJsonFileCreationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonFileCreationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonFileCreationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonFileCreationDatetime.update({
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
        assert self.failedGetJsonFileCreationDatetime.targetFilePath == "data/updated.json"
        assert self.failedGetJsonFileCreationDatetime.targetFileName == "updated.json"
        assert self.failedGetJsonFileCreationDatetime.targetFileSize == 88
        assert self.failedGetJsonFileCreationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonFileCreationDatetime.targetId == 43
        assert self.failedGetJsonFileCreationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonFileCreationDatetime(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get json file creation datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileCreationDatetime_identity",
            description="instance of failed get json file creation datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileCreationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json file creation datetime error_identity",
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
                FailedGetJsonFileCreationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetJsonFileCreationDatetime.__init_from_json__(instance.to_json()),
                FailedGetJsonFileCreationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileEvent)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, FailedGetFileCreationDatetime)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileEvent)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileAccessError)
        assert isinstance(self.failedGetJsonFileCreationDatetime, JsonFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetJsonFileCreationDatetime.set_target_from_file, self.failedGetJsonFileCreationDatetime.set_target_from_instance):
            self.failedGetJsonFileCreationDatetime.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFileCreationDatetime.targetJsonIsValid == True
            assert self.failedGetJsonFileCreationDatetime.targetJsonRootType == "object"
            assert self.failedGetJsonFileCreationDatetime.targetJsonLength == 2

            checksum = self.failedGetJsonFileCreationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonFileCreationDatetime.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonFileCreationDatetime()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileCreationDatetime(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonFileCreationDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonFileCreationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonFileCreationDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonFileCreationDatetime, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonFileCreationDatetime, attrName)
            assert getattr(self.failedGetJsonFileCreationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonFileCreationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonFileCreationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonFileCreationDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonFileCreationDatetime.to_dict() == {}
            assert str(self.failedGetJsonFileCreationDatetime) == "class not conform"

            setattr(self.failedGetJsonFileCreationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonFileCreationDatetime.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonFileCreationDatetime.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonFileCreationDatetime.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonFileCreationDatetime
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedGetJsonFileCreationDatetime.to_dict()
        checksum = self.failedGetJsonFileCreationDatetime.checksum

        assert self.failedGetJsonFileCreationDatetime.update("not_a_dict") == False
        assert self.failedGetJsonFileCreationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetJsonFileCreationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetJsonFileCreationDatetime.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFileCreationDatetime.checksum == checksum

        with mock.patch.object(FailedGetFileCreationDatetime, "to_dict", return_value=False):
            assert self.failedGetJsonFileCreationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetFileCreationDatetime, "from_dict", return_value=False):
            assert self.failedGetJsonFileCreationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetFileCreationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonFileCreationDatetime.check_attributes_conformity() == False

        self.failedGetJsonFileCreationDatetime.lock()
        assert self.failedGetJsonFileCreationDatetime.update({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFileCreationDatetime.from_dict(data) == False
