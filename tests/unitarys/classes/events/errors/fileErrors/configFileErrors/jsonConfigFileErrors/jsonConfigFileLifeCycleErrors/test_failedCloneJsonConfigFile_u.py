"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCloneJsonConfigFile import *

class Test_failedCloneJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedCloneJsonConfigFile

            attribute:
                failedCloneJsonConfigFile: class to test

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
        self.failedCloneJsonConfigFile = FailedCloneJsonConfigFile(
            id=1,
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
            eventType="jsonConfigFileLifeCycleError",
            event="failed clone json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCloneJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCloneJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCloneFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCloneJsonConfigFile, FailedCloneJsonConfigFile)
        assert isinstance(self.failedCloneJsonConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCloneJsonConfigFile, ClassLifeCycleError)
        assert isinstance(self.failedCloneJsonConfigFile, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneJsonConfigFile, ClassError)
        assert isinstance(self.failedCloneJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedCloneJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedCloneJsonConfigFile, ClassEvent)
        assert isinstance(self.failedCloneJsonConfigFile, Error)
        assert isinstance(self.failedCloneJsonConfigFile, Event)
        assert isinstance(self.failedCloneJsonConfigFile, MainClass)
        assert isinstance(self.failedCloneJsonConfigFile, Exception)

        assert self.failedCloneJsonConfigFile.id == 1
        assert self.failedCloneJsonConfigFile.targetId == 42
        assert self.failedCloneJsonConfigFile.eventType == "jsonConfigFileLifeCycleError"
        assert self.failedCloneJsonConfigFile.event == "failed clone json config file"
        assert self.failedCloneJsonConfigFile.eventCode == 500
        assert self.failedCloneJsonConfigFile.classType == "FailedCloneJsonConfigFile"
        assert self.failedCloneJsonConfigFile.className == "FailedCloneJsonConfigFile"
        assert self.failedCloneJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCloneJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileLifeCycleError"
        assert defaultErr.event == "failed clone json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCloneJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCloneJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedCloneJsonConfigFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCloneJsonConfigFile.to_dict()
        createdError = FailedCloneJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCloneJsonConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneJsonConfigFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCloneJsonConfigFile.to_json()
        createdError = FailedCloneJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCloneJsonConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneJsonConfigFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCloneJsonConfigFile.to_bytes()
        createdError = FailedCloneJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCloneJsonConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneJsonConfigFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCloneJsonConfigFile.set_target_from_file, self.failedCloneJsonConfigFile.set_target_from_instance):
            self.failedCloneJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCloneJsonConfigFile.targetId == 55
            assert self.failedCloneJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedCloneJsonConfigFile.targetClassId == 12
            assert self.failedCloneJsonConfigFile.targetClassCode == 0x120
            assert self.failedCloneJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedCloneJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedCloneJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCloneJsonConfigFile.targetId == 55
            assert self.failedCloneJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedCloneJsonConfigFile.lock()
        assert self.failedCloneJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedCloneJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCloneJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCloneJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCloneJsonConfigFile.update({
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
        assert self.failedCloneJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedCloneJsonConfigFile.targetFileName == "updated.json"
        assert self.failedCloneJsonConfigFile.targetFileSize == 88
        assert self.failedCloneJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCloneJsonConfigFile.targetId == 43
        assert self.failedCloneJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCloneJsonConfigFile(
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
            eventType="fileLifeCycleError_identity",
            event="failed clone file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCloneFile_identity",
            description="instance of failed clone json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCloneFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed clone json config file error_identity",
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
                FailedCloneJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedCloneJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedCloneJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCloneJsonConfigFile, FileEvent)
        assert isinstance(self.failedCloneJsonConfigFile, FileError)
        assert isinstance(self.failedCloneJsonConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCloneJsonConfigFile, FailedCloneFile)
        assert isinstance(self.failedCloneJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedCloneJsonConfigFile, JsonFileError)
        assert isinstance(self.failedCloneJsonConfigFile, JsonFileLifeCycleError)
        assert isinstance(self.failedCloneJsonConfigFile, FailedCloneJsonFile)
        assert isinstance(self.failedCloneJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCloneJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedCloneJsonConfigFile, ConfigFileLifeCycleError)
        assert isinstance(self.failedCloneJsonConfigFile, FailedCloneConfigFile)
        assert isinstance(self.failedCloneJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedCloneJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedCloneJsonConfigFile, JsonConfigFileLifeCycleError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCloneJsonConfigFile.set_target_from_file, self.failedCloneJsonConfigFile.set_target_from_instance):
            self.failedCloneJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCloneJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneJsonConfigFile.targetJsonIsValid == True
            assert self.failedCloneJsonConfigFile.targetJsonRootType == "object"
            assert self.failedCloneJsonConfigFile.targetJsonLength == 2

            checksum = self.failedCloneJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCloneJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCloneJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCloneJsonConfigFile, attrName, newValue)
            assert getattr(self.failedCloneJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneJsonConfigFile, attrName, badValue)

            assert getattr(self.failedCloneJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCloneJsonConfigFile, attrName)
            assert getattr(self.failedCloneJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCloneJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCloneJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCloneJsonConfigFile.check_attributes_conformity() == False
            assert self.failedCloneJsonConfigFile.to_dict() == {}
            assert str(self.failedCloneJsonConfigFile) == "class not conform"

            setattr(self.failedCloneJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedCloneJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCloneJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCloneJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCloneJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCloneJsonConfigFile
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

        for setTarget in (self.failedCloneJsonConfigFile.set_target_from_file, self.failedCloneJsonConfigFile.set_target_from_instance):
            self.failedCloneJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCloneJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneJsonConfigFile.targetConfigIsValid == True
            assert self.failedCloneJsonConfigFile.targetConfigFormat == "json"
            assert self.failedCloneJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedCloneJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCloneJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCloneJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCloneJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCloneJsonConfigFile, attrName, newValue)
            assert getattr(self.failedCloneJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneJsonConfigFile, attrName, badValue)

            assert getattr(self.failedCloneJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCloneJsonConfigFile, attrName)
            assert getattr(self.failedCloneJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCloneJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCloneJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCloneJsonConfigFile.check_attributes_conformity() == False
            assert self.failedCloneJsonConfigFile.to_dict() == {}
            assert str(self.failedCloneJsonConfigFile) == "class not conform"

            setattr(self.failedCloneJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedCloneJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCloneJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCloneJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCloneJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCloneJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCloneJsonConfigFile.to_dict()
        checksum = self.failedCloneJsonConfigFile.checksum

        assert self.failedCloneJsonConfigFile.update("not_a_dict") == False
        assert self.failedCloneJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedCloneJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedCloneJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCloneJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedCloneJsonFile, "to_dict", return_value=False):
            assert self.failedCloneJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedCloneJsonFile, "from_dict", return_value=False):
            assert self.failedCloneJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedCloneJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedCloneJsonConfigFile.check_attributes_conformity() == False

        self.failedCloneJsonConfigFile.lock()
        assert self.failedCloneJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedCloneJsonConfigFile.from_dict(data) == False