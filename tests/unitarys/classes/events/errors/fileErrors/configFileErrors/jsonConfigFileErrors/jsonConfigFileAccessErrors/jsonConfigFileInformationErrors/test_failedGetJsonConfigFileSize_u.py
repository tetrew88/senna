"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileSize import *

class Test_failedGetJsonConfigFileSize_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileSize

            attribute:
                failedGetJsonConfigFileSize: class to test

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
        self.failedGetJsonConfigFileSize = FailedGetJsonConfigFileSize(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileInformationError",
            event="failed get json config file size",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonConfigFileSize",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonConfigFileSize",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileSizeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonConfigFileSize, FailedGetJsonConfigFileSize)
        assert isinstance(self.failedGetJsonConfigFileSize, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileSize, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, ClassAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, ClassAccessEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, ClassError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, ClassEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, Error)
        assert isinstance(self.failedGetJsonConfigFileSize, Event)
        assert isinstance(self.failedGetJsonConfigFileSize, MainClass)
        assert isinstance(self.failedGetJsonConfigFileSize, Exception)

        assert self.failedGetJsonConfigFileSize.id == 1
        assert self.failedGetJsonConfigFileSize.accessorName == "testAccessor"
        assert self.failedGetJsonConfigFileSize.accessType == "get"
        assert self.failedGetJsonConfigFileSize.targetId == 42
        assert self.failedGetJsonConfigFileSize.eventType == "jsonConfigFileInformationError"
        assert self.failedGetJsonConfigFileSize.event == "failed get json config file size"
        assert self.failedGetJsonConfigFileSize.eventCode == 500
        assert self.failedGetJsonConfigFileSize.classType == "FailedGetJsonConfigFileSize"
        assert self.failedGetJsonConfigFileSize.className == "FailedGetJsonConfigFileSize"
        assert self.failedGetJsonConfigFileSize.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonConfigFileSize(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed get json config file size"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonConfigFileSize"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonConfigFileSize):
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
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonConfigFileSize.to_dict()
        createdError = FailedGetJsonConfigFileSize.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonConfigFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileSize.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonConfigFileSize.to_json()
        createdError = FailedGetJsonConfigFileSize.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonConfigFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileSize.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonConfigFileSize.to_bytes()
        createdError = FailedGetJsonConfigFileSize.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonConfigFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileSize.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedGetJsonConfigFileSize.set_target_from_file, self.failedGetJsonConfigFileSize.set_target_from_instance):
            self.failedGetJsonConfigFileSize.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileSize.targetId == 55
            assert self.failedGetJsonConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileSize.targetClassName == "CustomFile"
            assert self.failedGetJsonConfigFileSize.targetClassId == 12
            assert self.failedGetJsonConfigFileSize.targetClassCode == 0x120
            assert self.failedGetJsonConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileSize.targetFileName == sourceFile.fileName
            assert self.failedGetJsonConfigFileSize.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonConfigFileSize.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonConfigFileSize.targetId == 55
            assert self.failedGetJsonConfigFileSize.targetFileSize == sourceFile.fileSize

        self.failedGetJsonConfigFileSize.lock()
        assert self.failedGetJsonConfigFileSize.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonConfigFileSize.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonConfigFileSize.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonConfigFileSize.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetJsonConfigFileSize.targetFilePath == "data/updated.json"
        assert self.failedGetJsonConfigFileSize.targetFileName == "updated.json"
        assert self.failedGetJsonConfigFileSize.targetFileSize == 88
        assert self.failedGetJsonConfigFileSize.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonConfigFileSize.targetId == 43
        assert self.failedGetJsonConfigFileSize.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonConfigFileSize(
            accessorName="_identity",
            accessType="get_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="failed get json config file size_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileSize_identity",
            description="instance of failed get json config file size error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileSize_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json config file size error_identity",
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
                FailedGetJsonConfigFileSize.__init_from_dict__(instance.to_dict()),
                FailedGetJsonConfigFileSize.__init_from_json__(instance.to_json()),
                FailedGetJsonConfigFileSize.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonConfigFileSize, FileEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, FileError)
        assert isinstance(self.failedGetJsonConfigFileSize, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileSize, FailedGetFileSize)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonFileEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonFileError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileSize, FailedGetJsonFileSize)
        assert isinstance(self.failedGetJsonConfigFileSize, ConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, ConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileSize, ConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, ConfigFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileSize, FailedGetConfigFileSize)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileSize, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFileSize.set_target_from_file, self.failedGetJsonConfigFileSize.set_target_from_instance):
            self.failedGetJsonConfigFileSize.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileSize.targetJsonIsValid == True
            assert self.failedGetJsonConfigFileSize.targetJsonRootType == "object"
            assert self.failedGetJsonConfigFileSize.targetJsonLength == 2

            checksum = self.failedGetJsonConfigFileSize.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileSize.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonConfigFileSize()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonConfigFileSize, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileSize, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileSize, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileSize, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileSize, attrName)
            assert getattr(self.failedGetJsonConfigFileSize, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileSize, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileSize, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileSize.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileSize.to_dict() == {}
            assert str(self.failedGetJsonConfigFileSize) == "class not conform"

            setattr(self.failedGetJsonConfigFileSize, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileSize.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonConfigFileSize.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonConfigFileSize.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileSize
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFileSize.set_target_from_file, self.failedGetJsonConfigFileSize.set_target_from_instance):
            self.failedGetJsonConfigFileSize.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileSize.targetConfigIsValid == True
            assert self.failedGetJsonConfigFileSize.targetConfigFormat == "json"
            assert self.failedGetJsonConfigFileSize.targetConfigIsComplete == True

            checksum = self.failedGetJsonConfigFileSize.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileSize.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetJsonConfigFileSize()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileSize(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetJsonConfigFileSize, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileSize, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileSize, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileSize, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileSize, attrName)
            assert getattr(self.failedGetJsonConfigFileSize, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileSize, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileSize, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileSize.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileSize.to_dict() == {}
            assert str(self.failedGetJsonConfigFileSize) == "class not conform"

            setattr(self.failedGetJsonConfigFileSize, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileSize.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetJsonConfigFileSize.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetJsonConfigFileSize.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetJsonConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileSize
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetJsonConfigFileSize.to_dict()
        checksum = self.failedGetJsonConfigFileSize.checksum

        assert self.failedGetJsonConfigFileSize.update("not_a_dict") == False
        assert self.failedGetJsonConfigFileSize.update({"unknownKey": 1}) == False
        assert self.failedGetJsonConfigFileSize.from_dict("not_a_dict") == False
        assert self.failedGetJsonConfigFileSize.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileSize.checksum == checksum

        with mock.patch.object(FailedGetJsonFileSize, "to_dict", return_value=False):
            assert self.failedGetJsonConfigFileSize.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileSize, "from_dict", return_value=False):
            assert self.failedGetJsonConfigFileSize.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileSize, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonConfigFileSize.check_attributes_conformity() == False

        self.failedGetJsonConfigFileSize.lock()
        assert self.failedGetJsonConfigFileSize.update({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileSize.from_dict(data) == False