"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileSymlink import *

class Test_failedCheckJsonFileSymlink_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileSymlink

            attribute:
                failedCheckJsonFileSymlink: class to test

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
        self.failedCheckJsonFileSymlink = FailedCheckJsonFileSymlink(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check json file symlink",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonFileSymlink",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonFileSymlink",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileSymlinkTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonFileSymlink, FailedCheckJsonFileSymlink)
        assert isinstance(self.failedCheckJsonFileSymlink, FileInformationError)
        assert isinstance(self.failedCheckJsonFileSymlink, FileAccessError)
        assert isinstance(self.failedCheckJsonFileSymlink, ClassAccessError)
        assert isinstance(self.failedCheckJsonFileSymlink, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonFileSymlink, ClassError)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileError)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileSymlink, ClassEvent)
        assert isinstance(self.failedCheckJsonFileSymlink, Error)
        assert isinstance(self.failedCheckJsonFileSymlink, Event)
        assert isinstance(self.failedCheckJsonFileSymlink, MainClass)
        assert isinstance(self.failedCheckJsonFileSymlink, Exception)

        assert self.failedCheckJsonFileSymlink.id == 1
        assert self.failedCheckJsonFileSymlink.accessorName == "testAccessor"
        assert self.failedCheckJsonFileSymlink.accessType == "check"
        assert self.failedCheckJsonFileSymlink.targetId == 42
        assert self.failedCheckJsonFileSymlink.eventType == "jsonFileInformationError"
        assert self.failedCheckJsonFileSymlink.event == "failed check json file symlink"
        assert self.failedCheckJsonFileSymlink.eventCode == 500
        assert self.failedCheckJsonFileSymlink.classType == "FailedCheckJsonFileSymlink"
        assert self.failedCheckJsonFileSymlink.className == "FailedCheckJsonFileSymlink"
        assert self.failedCheckJsonFileSymlink.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonFileSymlink(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileInformationError"
        assert defaultErr.event == "failed check json file symlink"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonFileSymlink"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonFileSymlink):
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
            FailedCheckJsonFileSymlink(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonFileSymlink.to_dict()
        createdError = FailedCheckJsonFileSymlink.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileSymlink.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonFileSymlink.to_json()
        createdError = FailedCheckJsonFileSymlink.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileSymlink.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonFileSymlink.to_bytes()
        createdError = FailedCheckJsonFileSymlink.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileSymlink.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonFileSymlink.set_target_from_file, self.failedCheckJsonFileSymlink.set_target_from_instance):
            self.failedCheckJsonFileSymlink.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileSymlink.targetId == 55
            assert self.failedCheckJsonFileSymlink.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileSymlink.targetClassName == "CustomFile"
            assert self.failedCheckJsonFileSymlink.targetClassId == 12
            assert self.failedCheckJsonFileSymlink.targetClassCode == 0x120
            assert self.failedCheckJsonFileSymlink.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileSymlink.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonFileSymlink.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonFileSymlink.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonFileSymlink.targetId == 55
            assert self.failedCheckJsonFileSymlink.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonFileSymlink.lock()
        assert self.failedCheckJsonFileSymlink.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonFileSymlink.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonFileSymlink.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonFileSymlink(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonFileSymlink.update({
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
        assert self.failedCheckJsonFileSymlink.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonFileSymlink.targetFileName == "updated.json"
        assert self.failedCheckJsonFileSymlink.targetFileSize == 88
        assert self.failedCheckJsonFileSymlink.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonFileSymlink.targetId == 43
        assert self.failedCheckJsonFileSymlink.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonFileSymlink(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check json file symlink_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check json file symlink error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json file symlink error_identity",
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
                FailedCheckJsonFileSymlink.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonFileSymlink.__init_from_json__(instance.to_json()),
                FailedCheckJsonFileSymlink.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonFileSymlink, FileEvent)
        assert isinstance(self.failedCheckJsonFileSymlink, FileError)
        assert isinstance(self.failedCheckJsonFileSymlink, FileAccessError)
        assert isinstance(self.failedCheckJsonFileSymlink, FileInformationError)
        assert isinstance(self.failedCheckJsonFileSymlink, FailedCheckFileSymlink)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileError)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonFileSymlink, JsonFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckJsonFileSymlink.set_target_from_file, self.failedCheckJsonFileSymlink.set_target_from_instance):
            self.failedCheckJsonFileSymlink.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileSymlink.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileSymlink.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileSymlink.targetJsonIsValid == True
            assert self.failedCheckJsonFileSymlink.targetJsonRootType == "object"
            assert self.failedCheckJsonFileSymlink.targetJsonLength == 2

            checksum = self.failedCheckJsonFileSymlink.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonFileSymlink.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonFileSymlink()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileSymlink(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonFileSymlink, attrName, newValue)
            assert getattr(self.failedCheckJsonFileSymlink, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonFileSymlink, attrName, badValue)

            assert getattr(self.failedCheckJsonFileSymlink, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonFileSymlink, attrName)
            assert getattr(self.failedCheckJsonFileSymlink, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonFileSymlink, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonFileSymlink, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonFileSymlink.check_attributes_conformity() == False
            assert self.failedCheckJsonFileSymlink.to_dict() == {}
            assert str(self.failedCheckJsonFileSymlink) == "class not conform"

            setattr(self.failedCheckJsonFileSymlink, f"_{attrName}", goodValue)
            assert self.failedCheckJsonFileSymlink.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonFileSymlink.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonFileSymlink.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonFileSymlink(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonFileSymlink
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedCheckJsonFileSymlink.to_dict()
        checksum = self.failedCheckJsonFileSymlink.checksum

        assert self.failedCheckJsonFileSymlink.update("not_a_dict") == False
        assert self.failedCheckJsonFileSymlink.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonFileSymlink.from_dict("not_a_dict") == False
        assert self.failedCheckJsonFileSymlink.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonFileSymlink.checksum == checksum

        with mock.patch.object(FailedCheckFileSymlink, "to_dict", return_value=False):
            assert self.failedCheckJsonFileSymlink.to_dict() == {}
        with mock.patch.object(FailedCheckFileSymlink, "from_dict", return_value=False):
            assert self.failedCheckJsonFileSymlink.from_dict(data) == False
        with mock.patch.object(FailedCheckFileSymlink, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonFileSymlink.check_attributes_conformity() == False

        self.failedCheckJsonFileSymlink.lock()
        assert self.failedCheckJsonFileSymlink.update({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonFileSymlink.from_dict(data) == False
