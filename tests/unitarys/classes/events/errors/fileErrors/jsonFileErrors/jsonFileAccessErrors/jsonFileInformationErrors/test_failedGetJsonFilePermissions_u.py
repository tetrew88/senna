"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFilePermissions import *

class Test_failedGetJsonFilePermissions_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonFilePermissions

            attribute:
                failedGetJsonFilePermissions: class to test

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
        self.failedGetJsonFilePermissions = FailedGetJsonFilePermissions(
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
            event="failed get json file permissions",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonFilePermissions",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonFilePermissions",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFilePermissionsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonFilePermissions, FailedGetJsonFilePermissions)
        assert isinstance(self.failedGetJsonFilePermissions, FileInformationError)
        assert isinstance(self.failedGetJsonFilePermissions, FileAccessError)
        assert isinstance(self.failedGetJsonFilePermissions, ClassAccessError)
        assert isinstance(self.failedGetJsonFilePermissions, ClassAccessEvent)
        assert isinstance(self.failedGetJsonFilePermissions, ClassError)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileError)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileEvent)
        assert isinstance(self.failedGetJsonFilePermissions, ClassEvent)
        assert isinstance(self.failedGetJsonFilePermissions, Error)
        assert isinstance(self.failedGetJsonFilePermissions, Event)
        assert isinstance(self.failedGetJsonFilePermissions, MainClass)
        assert isinstance(self.failedGetJsonFilePermissions, Exception)

        assert self.failedGetJsonFilePermissions.id == 1
        assert self.failedGetJsonFilePermissions.accessorName == "testAccessor"
        assert self.failedGetJsonFilePermissions.accessType == "get"
        assert self.failedGetJsonFilePermissions.targetId == 42
        assert self.failedGetJsonFilePermissions.eventType == "jsonFileInformationError"
        assert self.failedGetJsonFilePermissions.event == "failed get json file permissions"
        assert self.failedGetJsonFilePermissions.eventCode == 500
        assert self.failedGetJsonFilePermissions.classType == "FailedGetJsonFilePermissions"
        assert self.failedGetJsonFilePermissions.className == "FailedGetJsonFilePermissions"
        assert self.failedGetJsonFilePermissions.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonFilePermissions(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileInformationError"
        assert defaultErr.event == "failed get json file permissions"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonFilePermissions"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonFilePermissions):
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
            FailedGetJsonFilePermissions(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonFilePermissions.to_dict()
        createdError = FailedGetJsonFilePermissions.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonFilePermissions)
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
            FailedGetJsonFilePermissions.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFilePermissions.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonFilePermissions.to_json()
        createdError = FailedGetJsonFilePermissions.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonFilePermissions)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFilePermissions.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonFilePermissions.to_bytes()
        createdError = FailedGetJsonFilePermissions.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonFilePermissions)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonFilePermissions.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonFilePermissions.set_target_from_file, self.failedGetJsonFilePermissions.set_target_from_instance):
            self.failedGetJsonFilePermissions.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFilePermissions.targetId == 55
            assert self.failedGetJsonFilePermissions.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFilePermissions.targetClassName == "CustomFile"
            assert self.failedGetJsonFilePermissions.targetClassId == 12
            assert self.failedGetJsonFilePermissions.targetClassCode == 0x120
            assert self.failedGetJsonFilePermissions.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFilePermissions.targetFileName == sourceFile.fileName
            assert self.failedGetJsonFilePermissions.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonFilePermissions.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonFilePermissions.targetId == 55
            assert self.failedGetJsonFilePermissions.targetFileSize == sourceFile.fileSize

        self.failedGetJsonFilePermissions.lock()
        assert self.failedGetJsonFilePermissions.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonFilePermissions.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonFilePermissions.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonFilePermissions(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonFilePermissions.update({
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
        assert self.failedGetJsonFilePermissions.targetFilePath == "data/updated.json"
        assert self.failedGetJsonFilePermissions.targetFileName == "updated.json"
        assert self.failedGetJsonFilePermissions.targetFileSize == 88
        assert self.failedGetJsonFilePermissions.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonFilePermissions.targetId == 43
        assert self.failedGetJsonFilePermissions.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonFilePermissions(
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
            event="failed get json file permissions_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFilePermissions_identity",
            description="instance of failed get json file permissions error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFilePermissions_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json file permissions error_identity",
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
                FailedGetJsonFilePermissions.__init_from_dict__(instance.to_dict()),
                FailedGetJsonFilePermissions.__init_from_json__(instance.to_json()),
                FailedGetJsonFilePermissions.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonFilePermissions, FileEvent)
        assert isinstance(self.failedGetJsonFilePermissions, FileError)
        assert isinstance(self.failedGetJsonFilePermissions, FileAccessError)
        assert isinstance(self.failedGetJsonFilePermissions, FileInformationError)
        assert isinstance(self.failedGetJsonFilePermissions, FailedGetFilePermissions)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileEvent)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileError)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileAccessError)
        assert isinstance(self.failedGetJsonFilePermissions, JsonFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetJsonFilePermissions.set_target_from_file, self.failedGetJsonFilePermissions.set_target_from_instance):
            self.failedGetJsonFilePermissions.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonFilePermissions.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonFilePermissions.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonFilePermissions.targetJsonIsValid == True
            assert self.failedGetJsonFilePermissions.targetJsonRootType == "object"
            assert self.failedGetJsonFilePermissions.targetJsonLength == 2

            checksum = self.failedGetJsonFilePermissions.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonFilePermissions.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonFilePermissions()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonFilePermissions(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonFilePermissions, attrName, newValue)
            assert getattr(self.failedGetJsonFilePermissions, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonFilePermissions, attrName, badValue)

            assert getattr(self.failedGetJsonFilePermissions, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonFilePermissions, attrName)
            assert getattr(self.failedGetJsonFilePermissions, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonFilePermissions, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonFilePermissions, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonFilePermissions.check_attributes_conformity() == False
            assert self.failedGetJsonFilePermissions.to_dict() == {}
            assert str(self.failedGetJsonFilePermissions) == "class not conform"

            setattr(self.failedGetJsonFilePermissions, f"_{attrName}", goodValue)
            assert self.failedGetJsonFilePermissions.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonFilePermissions.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonFilePermissions.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonFilePermissions(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonFilePermissions
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedGetJsonFilePermissions.to_dict()
        checksum = self.failedGetJsonFilePermissions.checksum

        assert self.failedGetJsonFilePermissions.update("not_a_dict") == False
        assert self.failedGetJsonFilePermissions.update({"unknownKey": 1}) == False
        assert self.failedGetJsonFilePermissions.from_dict("not_a_dict") == False
        assert self.failedGetJsonFilePermissions.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFilePermissions.checksum == checksum

        with mock.patch.object(FailedGetFilePermissions, "to_dict", return_value=False):
            assert self.failedGetJsonFilePermissions.to_dict() == {}
        with mock.patch.object(FailedGetFilePermissions, "from_dict", return_value=False):
            assert self.failedGetJsonFilePermissions.from_dict(data) == False
        with mock.patch.object(FailedGetFilePermissions, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonFilePermissions.check_attributes_conformity() == False

        self.failedGetJsonFilePermissions.lock()
        assert self.failedGetJsonFilePermissions.update({"targetJsonIsValid": False}) == False
        assert self.failedGetJsonFilePermissions.from_dict(data) == False
