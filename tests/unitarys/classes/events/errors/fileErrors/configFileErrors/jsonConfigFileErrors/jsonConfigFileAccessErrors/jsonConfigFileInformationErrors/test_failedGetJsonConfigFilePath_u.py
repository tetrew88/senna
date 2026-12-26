"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFilePath import *

class Test_failedGetJsonConfigFilePath_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFilePath

            attribute:
                failedGetJsonConfigFilePath: class to test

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
        self.failedGetJsonConfigFilePath = FailedGetJsonConfigFilePath(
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
            event="failed get json config file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonConfigFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonConfigFilePath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFilePathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonConfigFilePath, FailedGetJsonConfigFilePath)
        assert isinstance(self.failedGetJsonConfigFilePath, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFilePath, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, ClassAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, ClassAccessEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, ClassError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, ClassEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, Error)
        assert isinstance(self.failedGetJsonConfigFilePath, Event)
        assert isinstance(self.failedGetJsonConfigFilePath, MainClass)
        assert isinstance(self.failedGetJsonConfigFilePath, Exception)

        assert self.failedGetJsonConfigFilePath.id == 1
        assert self.failedGetJsonConfigFilePath.accessorName == "testAccessor"
        assert self.failedGetJsonConfigFilePath.accessType == "get"
        assert self.failedGetJsonConfigFilePath.targetId == 42
        assert self.failedGetJsonConfigFilePath.eventType == "jsonConfigFileInformationError"
        assert self.failedGetJsonConfigFilePath.event == "failed get json config file path"
        assert self.failedGetJsonConfigFilePath.eventCode == 500
        assert self.failedGetJsonConfigFilePath.classType == "FailedGetJsonConfigFilePath"
        assert self.failedGetJsonConfigFilePath.className == "FailedGetJsonConfigFilePath"
        assert self.failedGetJsonConfigFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonConfigFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed get json config file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonConfigFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonConfigFilePath):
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
            FailedGetJsonConfigFilePath(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonConfigFilePath.to_dict()
        createdError = FailedGetJsonConfigFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonConfigFilePath)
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
            FailedGetJsonConfigFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFilePath.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonConfigFilePath.to_json()
        createdError = FailedGetJsonConfigFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonConfigFilePath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFilePath.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonConfigFilePath.to_bytes()
        createdError = FailedGetJsonConfigFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonConfigFilePath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFilePath.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonConfigFilePath.set_target_from_file, self.failedGetJsonConfigFilePath.set_target_from_instance):
            self.failedGetJsonConfigFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFilePath.targetId == 55
            assert self.failedGetJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFilePath.targetClassName == "CustomFile"
            assert self.failedGetJsonConfigFilePath.targetClassId == 12
            assert self.failedGetJsonConfigFilePath.targetClassCode == 0x120
            assert self.failedGetJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFilePath.targetFileName == sourceFile.fileName
            assert self.failedGetJsonConfigFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonConfigFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonConfigFilePath.targetId == 55
            assert self.failedGetJsonConfigFilePath.targetFileSize == sourceFile.fileSize

        self.failedGetJsonConfigFilePath.lock()
        assert self.failedGetJsonConfigFilePath.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonConfigFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonConfigFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonConfigFilePath.update({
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
        assert self.failedGetJsonConfigFilePath.targetFilePath == "data/updated.json"
        assert self.failedGetJsonConfigFilePath.targetFileName == "updated.json"
        assert self.failedGetJsonConfigFilePath.targetFileSize == 88
        assert self.failedGetJsonConfigFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonConfigFilePath.targetId == 43
        assert self.failedGetJsonConfigFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonConfigFilePath(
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
            event="failed get json config file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFilePath_identity",
            description="instance of failed get json config file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json config file path error_identity",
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
                FailedGetJsonConfigFilePath.__init_from_dict__(instance.to_dict()),
                FailedGetJsonConfigFilePath.__init_from_json__(instance.to_json()),
                FailedGetJsonConfigFilePath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonConfigFilePath, FileEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, FileError)
        assert isinstance(self.failedGetJsonConfigFilePath, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFilePath, FailedGetFilePath)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonFileEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonFileError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonFileAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonFileInformationError)
        assert isinstance(self.failedGetJsonConfigFilePath, FailedGetJsonFilePath)
        assert isinstance(self.failedGetJsonConfigFilePath, ConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, ConfigFileError)
        assert isinstance(self.failedGetJsonConfigFilePath, ConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, ConfigFileInformationError)
        assert isinstance(self.failedGetJsonConfigFilePath, FailedGetConfigFilePath)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFilePath, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFilePath.set_target_from_file, self.failedGetJsonConfigFilePath.set_target_from_instance):
            self.failedGetJsonConfigFilePath.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFilePath.targetJsonIsValid == True
            assert self.failedGetJsonConfigFilePath.targetJsonRootType == "object"
            assert self.failedGetJsonConfigFilePath.targetJsonLength == 2

            checksum = self.failedGetJsonConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFilePath.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonConfigFilePath()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonConfigFilePath, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFilePath, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFilePath, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFilePath, attrName)
            assert getattr(self.failedGetJsonConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFilePath.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFilePath.to_dict() == {}
            assert str(self.failedGetJsonConfigFilePath) == "class not conform"

            setattr(self.failedGetJsonConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFilePath.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonConfigFilePath.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonConfigFilePath.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFilePath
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

        for setTarget in (self.failedGetJsonConfigFilePath.set_target_from_file, self.failedGetJsonConfigFilePath.set_target_from_instance):
            self.failedGetJsonConfigFilePath.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFilePath.targetConfigIsValid == True
            assert self.failedGetJsonConfigFilePath.targetConfigFormat == "json"
            assert self.failedGetJsonConfigFilePath.targetConfigIsComplete == True

            checksum = self.failedGetJsonConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFilePath.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetJsonConfigFilePath()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFilePath(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetJsonConfigFilePath, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFilePath, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFilePath, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFilePath, attrName)
            assert getattr(self.failedGetJsonConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFilePath.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFilePath.to_dict() == {}
            assert str(self.failedGetJsonConfigFilePath) == "class not conform"

            setattr(self.failedGetJsonConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFilePath.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetJsonConfigFilePath.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetJsonConfigFilePath.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetJsonConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFilePath
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetJsonConfigFilePath.to_dict()
        checksum = self.failedGetJsonConfigFilePath.checksum

        assert self.failedGetJsonConfigFilePath.update("not_a_dict") == False
        assert self.failedGetJsonConfigFilePath.update({"unknownKey": 1}) == False
        assert self.failedGetJsonConfigFilePath.from_dict("not_a_dict") == False
        assert self.failedGetJsonConfigFilePath.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFilePath.checksum == checksum

        with mock.patch.object(FailedGetJsonFilePath, "to_dict", return_value=False):
            assert self.failedGetJsonConfigFilePath.to_dict() == {}
        with mock.patch.object(FailedGetJsonFilePath, "from_dict", return_value=False):
            assert self.failedGetJsonConfigFilePath.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonConfigFilePath.check_attributes_conformity() == False

        self.failedGetJsonConfigFilePath.lock()
        assert self.failedGetJsonConfigFilePath.update({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFilePath.from_dict(data) == False