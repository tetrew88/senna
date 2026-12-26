"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileCreationDatetime import *

class Test_failedGetJsonConfigFileCreationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileCreationDatetime

            attribute:
                failedGetJsonConfigFileCreationDatetime: class to test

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
        self.failedGetJsonConfigFileCreationDatetime = FailedGetJsonConfigFileCreationDatetime(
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
            event="failed get json config file creation datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonConfigFileCreationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonConfigFileCreationDatetime",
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
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FailedGetJsonConfigFileCreationDatetime)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ClassAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ClassError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ClassEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, Error)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, Event)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, MainClass)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, Exception)

        assert self.failedGetJsonConfigFileCreationDatetime.id == 1
        assert self.failedGetJsonConfigFileCreationDatetime.accessorName == "testAccessor"
        assert self.failedGetJsonConfigFileCreationDatetime.accessType == "get"
        assert self.failedGetJsonConfigFileCreationDatetime.targetId == 42
        assert self.failedGetJsonConfigFileCreationDatetime.eventType == "jsonConfigFileInformationError"
        assert self.failedGetJsonConfigFileCreationDatetime.event == "failed get json config file creation datetime"
        assert self.failedGetJsonConfigFileCreationDatetime.eventCode == 500
        assert self.failedGetJsonConfigFileCreationDatetime.classType == "FailedGetJsonConfigFileCreationDatetime"
        assert self.failedGetJsonConfigFileCreationDatetime.className == "FailedGetJsonConfigFileCreationDatetime"
        assert self.failedGetJsonConfigFileCreationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonConfigFileCreationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed get json config file creation datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonConfigFileCreationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonConfigFileCreationDatetime):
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
            FailedGetJsonConfigFileCreationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonConfigFileCreationDatetime.to_dict()
        createdError = FailedGetJsonConfigFileCreationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonConfigFileCreationDatetime)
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
            FailedGetJsonConfigFileCreationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileCreationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonConfigFileCreationDatetime.to_json()
        createdError = FailedGetJsonConfigFileCreationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonConfigFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileCreationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonConfigFileCreationDatetime.to_bytes()
        createdError = FailedGetJsonConfigFileCreationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonConfigFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileCreationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonConfigFileCreationDatetime.set_target_from_file, self.failedGetJsonConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetJsonConfigFileCreationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileCreationDatetime.targetId == 55
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassName == "CustomFile"
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassId == 12
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassCode == 0x120
            assert self.failedGetJsonConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileCreationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetJsonConfigFileCreationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonConfigFileCreationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonConfigFileCreationDatetime.targetId == 55
            assert self.failedGetJsonConfigFileCreationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetJsonConfigFileCreationDatetime.lock()
        assert self.failedGetJsonConfigFileCreationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonConfigFileCreationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonConfigFileCreationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonConfigFileCreationDatetime.update({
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
        assert self.failedGetJsonConfigFileCreationDatetime.targetFilePath == "data/updated.json"
        assert self.failedGetJsonConfigFileCreationDatetime.targetFileName == "updated.json"
        assert self.failedGetJsonConfigFileCreationDatetime.targetFileSize == 88
        assert self.failedGetJsonConfigFileCreationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonConfigFileCreationDatetime.targetId == 43
        assert self.failedGetJsonConfigFileCreationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonConfigFileCreationDatetime(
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
            event="failed get json config file creation datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileCreationDatetime_identity",
            description="instance of failed get json config file creation datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileCreationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json config file creation datetime error_identity",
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
                FailedGetJsonConfigFileCreationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetJsonConfigFileCreationDatetime.__init_from_json__(instance.to_json()),
                FailedGetJsonConfigFileCreationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FailedGetFileCreationDatetime)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonFileEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonFileError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FailedGetJsonFileCreationDatetime)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, ConfigFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, FailedGetConfigFileCreationDatetime)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileCreationDatetime, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFileCreationDatetime.set_target_from_file, self.failedGetJsonConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetJsonConfigFileCreationDatetime.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileCreationDatetime.targetJsonIsValid == True
            assert self.failedGetJsonConfigFileCreationDatetime.targetJsonRootType == "object"
            assert self.failedGetJsonConfigFileCreationDatetime.targetJsonLength == 2

            checksum = self.failedGetJsonConfigFileCreationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileCreationDatetime.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonConfigFileCreationDatetime()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonConfigFileCreationDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileCreationDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileCreationDatetime, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileCreationDatetime, attrName)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileCreationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileCreationDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileCreationDatetime.to_dict() == {}
            assert str(self.failedGetJsonConfigFileCreationDatetime) == "class not conform"

            setattr(self.failedGetJsonConfigFileCreationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileCreationDatetime.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonConfigFileCreationDatetime.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonConfigFileCreationDatetime.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileCreationDatetime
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

        for setTarget in (self.failedGetJsonConfigFileCreationDatetime.set_target_from_file, self.failedGetJsonConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetJsonConfigFileCreationDatetime.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileCreationDatetime.targetConfigIsValid == True
            assert self.failedGetJsonConfigFileCreationDatetime.targetConfigFormat == "json"
            assert self.failedGetJsonConfigFileCreationDatetime.targetConfigIsComplete == True

            checksum = self.failedGetJsonConfigFileCreationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileCreationDatetime.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetJsonConfigFileCreationDatetime()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileCreationDatetime(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetJsonConfigFileCreationDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileCreationDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileCreationDatetime, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileCreationDatetime, attrName)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileCreationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileCreationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileCreationDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileCreationDatetime.to_dict() == {}
            assert str(self.failedGetJsonConfigFileCreationDatetime) == "class not conform"

            setattr(self.failedGetJsonConfigFileCreationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileCreationDatetime.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetJsonConfigFileCreationDatetime.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetJsonConfigFileCreationDatetime.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetJsonConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileCreationDatetime
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetJsonConfigFileCreationDatetime.to_dict()
        checksum = self.failedGetJsonConfigFileCreationDatetime.checksum

        assert self.failedGetJsonConfigFileCreationDatetime.update("not_a_dict") == False
        assert self.failedGetJsonConfigFileCreationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetJsonConfigFileCreationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetJsonConfigFileCreationDatetime.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileCreationDatetime.checksum == checksum

        with mock.patch.object(FailedGetJsonFileCreationDatetime, "to_dict", return_value=False):
            assert self.failedGetJsonConfigFileCreationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileCreationDatetime, "from_dict", return_value=False):
            assert self.failedGetJsonConfigFileCreationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileCreationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonConfigFileCreationDatetime.check_attributes_conformity() == False

        self.failedGetJsonConfigFileCreationDatetime.lock()
        assert self.failedGetJsonConfigFileCreationDatetime.update({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileCreationDatetime.from_dict(data) == False