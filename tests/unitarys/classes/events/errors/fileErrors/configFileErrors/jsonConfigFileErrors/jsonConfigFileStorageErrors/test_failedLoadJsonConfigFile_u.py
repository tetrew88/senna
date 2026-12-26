"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedLoadJsonConfigFile import *

class Test_failedLoadJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedLoadJsonConfigFile

            attribute:
                failedLoadJsonConfigFile: class to test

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
        self.failedLoadJsonConfigFile = FailedLoadJsonConfigFile(
            id=1,
            storageName="local_sqlite",
            storageAction="load",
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
            eventType="jsonConfigFileStorageError",
            event="failed load json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLoadJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLoadJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLoadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLoadJsonConfigFile, FailedLoadJsonConfigFile)
        assert isinstance(self.failedLoadJsonConfigFile, FileStorageError)
        assert isinstance(self.failedLoadJsonConfigFile, ClassStorageError)
        assert isinstance(self.failedLoadJsonConfigFile, ClassStorageEvent)
        assert isinstance(self.failedLoadJsonConfigFile, ClassError)
        assert isinstance(self.failedLoadJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedLoadJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedLoadJsonConfigFile, ClassEvent)
        assert isinstance(self.failedLoadJsonConfigFile, Error)
        assert isinstance(self.failedLoadJsonConfigFile, Event)
        assert isinstance(self.failedLoadJsonConfigFile, MainClass)
        assert isinstance(self.failedLoadJsonConfigFile, Exception)

        assert self.failedLoadJsonConfigFile.id == 1
        assert self.failedLoadJsonConfigFile.storageName == "local_sqlite"
        assert self.failedLoadJsonConfigFile.storageAction == "load"
        assert self.failedLoadJsonConfigFile.targetId == 42
        assert self.failedLoadJsonConfigFile.eventType == "jsonConfigFileStorageError"
        assert self.failedLoadJsonConfigFile.event == "failed load json config file"
        assert self.failedLoadJsonConfigFile.eventCode == 500
        assert self.failedLoadJsonConfigFile.classType == "FailedLoadJsonConfigFile"
        assert self.failedLoadJsonConfigFile.className == "FailedLoadJsonConfigFile"
        assert self.failedLoadJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLoadJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "load"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStorageError"
        assert defaultErr.event == "failed load json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLoadJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLoadJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedLoadJsonConfigFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLoadJsonConfigFile.to_dict()
        createdError = FailedLoadJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLoadJsonConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "load"
        assert createdError.eventType == "jsonConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonConfigFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLoadJsonConfigFile.to_json()
        createdError = FailedLoadJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLoadJsonConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonConfigFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLoadJsonConfigFile.to_bytes()
        createdError = FailedLoadJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLoadJsonConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonConfigFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLoadJsonConfigFile.set_target_from_file, self.failedLoadJsonConfigFile.set_target_from_instance):
            self.failedLoadJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLoadJsonConfigFile.targetId == 55
            assert self.failedLoadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedLoadJsonConfigFile.targetClassId == 12
            assert self.failedLoadJsonConfigFile.targetClassCode == 0x120
            assert self.failedLoadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedLoadJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedLoadJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLoadJsonConfigFile.targetId == 55
            assert self.failedLoadJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedLoadJsonConfigFile.lock()
        assert self.failedLoadJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedLoadJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLoadJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLoadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLoadJsonConfigFile.update({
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
        assert self.failedLoadJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedLoadJsonConfigFile.targetFileName == "updated.json"
        assert self.failedLoadJsonConfigFile.targetFileSize == 88
        assert self.failedLoadJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLoadJsonConfigFile.targetId == 43
        assert self.failedLoadJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLoadJsonConfigFile(
            storageName="_identity",
            storageAction="load_identity",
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
            eventType="fileStorageError_identity",
            event="failed load file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLoadFile_identity",
            description="instance of failed load json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLoadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed load json config file error_identity",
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
                FailedLoadJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedLoadJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedLoadJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLoadJsonConfigFile, FileEvent)
        assert isinstance(self.failedLoadJsonConfigFile, FileError)
        assert isinstance(self.failedLoadJsonConfigFile, FileStorageError)
        assert isinstance(self.failedLoadJsonConfigFile, FailedLoadFile)
        assert isinstance(self.failedLoadJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedLoadJsonConfigFile, JsonFileError)
        assert isinstance(self.failedLoadJsonConfigFile, JsonFileStorageError)
        assert isinstance(self.failedLoadJsonConfigFile, FailedLoadJsonFile)
        assert isinstance(self.failedLoadJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedLoadJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedLoadJsonConfigFile, ConfigFileStorageError)
        assert isinstance(self.failedLoadJsonConfigFile, FailedLoadConfigFile)
        assert isinstance(self.failedLoadJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedLoadJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedLoadJsonConfigFile, JsonConfigFileStorageError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedLoadJsonConfigFile.set_target_from_file, self.failedLoadJsonConfigFile.set_target_from_instance):
            self.failedLoadJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedLoadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadJsonConfigFile.targetJsonIsValid == True
            assert self.failedLoadJsonConfigFile.targetJsonRootType == "object"
            assert self.failedLoadJsonConfigFile.targetJsonLength == 2

            checksum = self.failedLoadJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLoadJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedLoadJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedLoadJsonConfigFile, attrName, newValue)
            assert getattr(self.failedLoadJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadJsonConfigFile, attrName, badValue)

            assert getattr(self.failedLoadJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedLoadJsonConfigFile, attrName)
            assert getattr(self.failedLoadJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLoadJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLoadJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLoadJsonConfigFile.check_attributes_conformity() == False
            assert self.failedLoadJsonConfigFile.to_dict() == {}
            assert str(self.failedLoadJsonConfigFile) == "class not conform"

            setattr(self.failedLoadJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedLoadJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedLoadJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedLoadJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedLoadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLoadJsonConfigFile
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

        for setTarget in (self.failedLoadJsonConfigFile.set_target_from_file, self.failedLoadJsonConfigFile.set_target_from_instance):
            self.failedLoadJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedLoadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadJsonConfigFile.targetConfigIsValid == True
            assert self.failedLoadJsonConfigFile.targetConfigFormat == "json"
            assert self.failedLoadJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedLoadJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLoadJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedLoadJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedLoadJsonConfigFile, attrName, newValue)
            assert getattr(self.failedLoadJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadJsonConfigFile, attrName, badValue)

            assert getattr(self.failedLoadJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLoadJsonConfigFile, attrName)
            assert getattr(self.failedLoadJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLoadJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLoadJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLoadJsonConfigFile.check_attributes_conformity() == False
            assert self.failedLoadJsonConfigFile.to_dict() == {}
            assert str(self.failedLoadJsonConfigFile) == "class not conform"

            setattr(self.failedLoadJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedLoadJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedLoadJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedLoadJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedLoadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLoadJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedLoadJsonConfigFile.to_dict()
        checksum = self.failedLoadJsonConfigFile.checksum

        assert self.failedLoadJsonConfigFile.update("not_a_dict") == False
        assert self.failedLoadJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedLoadJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedLoadJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedLoadJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedLoadJsonFile, "to_dict", return_value=False):
            assert self.failedLoadJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedLoadJsonFile, "from_dict", return_value=False):
            assert self.failedLoadJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedLoadJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedLoadJsonConfigFile.check_attributes_conformity() == False

        self.failedLoadJsonConfigFile.lock()
        assert self.failedLoadJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedLoadJsonConfigFile.from_dict(data) == False