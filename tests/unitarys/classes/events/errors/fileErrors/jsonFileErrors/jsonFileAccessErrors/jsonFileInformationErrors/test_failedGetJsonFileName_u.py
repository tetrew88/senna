"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileName import *

class Test_failedGetJsonFileName_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonFileName

            attribute:
                failedGetJsonFileName: class to test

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
        self.failedGetJsonFileName = FailedGetJsonFileName(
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
            event="failed get json file name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonFileName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonFileName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonFileName, FailedGetJsonFileName)
        assert isinstance(self.failedGetJsonFileName, FileInformationError)
        assert isinstance(self.failedGetJsonFileName, FileAccessError)
        assert isinstance(self.failedGetJsonFileName, ClassAccessError)
        assert isinstance(self.failedGetJsonFileName, ClassAccessEvent)
        assert isinstance(self.failedGetJsonFileName, ClassError)
        assert isinstance(self.failedGetJsonFileName, JsonFileError)
        assert isinstance(self.failedGetJsonFileName, JsonFileEvent)
        assert isinstance(self.failedGetJsonFileName, ClassEvent)
        assert isinstance(self.failedGetJsonFileName, Error)
        assert isinstance(self.failedGetJsonFileName, Event)
        assert isinstance(self.failedGetJsonFileName, MainClass)
        assert isinstance(self.failedGetJsonFileName, Exception)

        assert self.failedGetJsonFileName.id == 1
        assert self.failedGetJsonFileName.accessorName == "testAccessor"
        assert self.failedGetJsonFileName.accessType == "get"
        assert self.failedGetJsonFileName.targetId == 42
        assert self.failedGetJsonFileName.eventType == "jsonFileInformationError"
        assert self.failedGetJsonFileName.event == "failed get json file name"
        assert self.failedGetJsonFileName.eventCode == 500
        assert self.failedGetJsonFileName.classType == "FailedGetJsonFileName"
        assert self.failedGetJsonFileName.className == "FailedGetJsonFileName"
        assert self.failedGetJsonFileName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonFileName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileInformationError"
        assert defaultErr.event == "failed get json file name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonFileName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonFileName):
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
            FailedGetJsonFileName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonFileName.to_dict()
        createdError = FailedGetJsonFileName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonFileName)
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
            FailedGetJsonFileName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonFileName.to_json()
        createdError = FailedGetJsonFileName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFileName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonFileName.to_bytes()
        createdError = FailedGetJsonFileName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFileName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFileName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonFileName.set_target_from_file, self.failedGetJsonFileName.set_target_from_instance):
            self.failedGetJsonFileName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFileName.targetId == 55
            assert self.failedGetJsonFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFileName.targetClassName == "CustomFile"
            assert self.failedGetJsonFileName.targetClassId == 12
            assert self.failedGetJsonFileName.targetClassCode == 0x120
            assert self.failedGetJsonFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFileName.targetFileName == sourceFile.fileName
            assert self.failedGetJsonFileName.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonFileName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonFileName.targetId == 55
            assert self.failedGetJsonFileName.targetFileSize == sourceFile.fileSize

        self.failedGetJsonFileName.lock()
        assert self.failedGetJsonFileName.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonFileName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonFileName.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonFileName.update({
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
        assert self.failedGetJsonFileName.targetFilePath == "data/updated.json"
        assert self.failedGetJsonFileName.targetFileName == "updated.json"
        assert self.failedGetJsonFileName.targetFileSize == 88
        assert self.failedGetJsonFileName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonFileName.targetId == 43
        assert self.failedGetJsonFileName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonFileName(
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
            event="failed get json file name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileName_identity",
            description="instance of failed get json file name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json file name error_identity",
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
                FailedGetJsonFileName.__init_from_dict__(instance.to_dict()),
                FailedGetJsonFileName.__init_from_json__(instance.to_json()),
                FailedGetJsonFileName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonFileName, FileEvent)
        assert isinstance(self.failedGetJsonFileName, FileError)
        assert isinstance(self.failedGetJsonFileName, FileAccessError)
        assert isinstance(self.failedGetJsonFileName, FileInformationError)
        assert isinstance(self.failedGetJsonFileName, FailedGetFileName)
        assert isinstance(self.failedGetJsonFileName, JsonFileEvent)
        assert isinstance(self.failedGetJsonFileName, JsonFileError)
        assert isinstance(self.failedGetJsonFileName, JsonFileAccessError)
        assert isinstance(self.failedGetJsonFileName, JsonFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetJsonFileName.set_target_from_file, self.failedGetJsonFileName.set_target_from_instance):
            self.failedGetJsonFileName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFileName.targetJsonIsValid == True
            assert self.failedGetJsonFileName.targetJsonRootType == "object"
            assert self.failedGetJsonFileName.targetJsonLength == 2

            checksum = self.failedGetJsonFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonFileName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonFileName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonFileName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonFileName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFileName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonFileName, attrName, newValue)
            assert getattr(self.failedGetJsonFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonFileName, attrName, badValue)

            assert getattr(self.failedGetJsonFileName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonFileName, attrName)
            assert getattr(self.failedGetJsonFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonFileName.check_attributes_conformity() == False
            assert self.failedGetJsonFileName.to_dict() == {}
            assert str(self.failedGetJsonFileName) == "class not conform"

            setattr(self.failedGetJsonFileName, f"_{attrName}", goodValue)
            assert self.failedGetJsonFileName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonFileName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonFileName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonFileName
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedGetJsonFileName.to_dict()
        checksum = self.failedGetJsonFileName.checksum

        assert self.failedGetJsonFileName.update("not_a_dict") == False
        assert self.failedGetJsonFileName.update({"unknownKey": 1}) == False
        assert self.failedGetJsonFileName.from_dict("not_a_dict") == False
        assert self.failedGetJsonFileName.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFileName.checksum == checksum

        with mock.patch.object(FailedGetFileName, "to_dict", return_value=False):
            assert self.failedGetJsonFileName.to_dict() == {}
        with mock.patch.object(FailedGetFileName, "from_dict", return_value=False):
            assert self.failedGetJsonFileName.from_dict(data) == False
        with mock.patch.object(FailedGetFileName, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonFileName.check_attributes_conformity() == False

        self.failedGetJsonFileName.lock()
        assert self.failedGetJsonFileName.update({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFileName.from_dict(data) == False
