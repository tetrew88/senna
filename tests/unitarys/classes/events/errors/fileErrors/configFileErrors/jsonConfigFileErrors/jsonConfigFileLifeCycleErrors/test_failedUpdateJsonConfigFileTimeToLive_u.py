"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFileTimeToLive import *

class Test_failedUpdateJsonConfigFileTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileTimeToLive

            attribute:
                failedUpdateJsonConfigFileTimeToLive: class to test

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
        self.failedUpdateJsonConfigFileTimeToLive = FailedUpdateJsonConfigFileTimeToLive(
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
            event="failed update json config file time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonConfigFileTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonConfigFileTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FailedUpdateJsonConfigFileTimeToLive)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ClassError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, Error)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, Event)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, MainClass)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, Exception)

        assert self.failedUpdateJsonConfigFileTimeToLive.id == 1
        assert self.failedUpdateJsonConfigFileTimeToLive.targetId == 42
        assert self.failedUpdateJsonConfigFileTimeToLive.eventType == "jsonConfigFileLifeCycleError"
        assert self.failedUpdateJsonConfigFileTimeToLive.event == "failed update json config file time to live"
        assert self.failedUpdateJsonConfigFileTimeToLive.eventCode == 500
        assert self.failedUpdateJsonConfigFileTimeToLive.classType == "FailedUpdateJsonConfigFileTimeToLive"
        assert self.failedUpdateJsonConfigFileTimeToLive.className == "FailedUpdateJsonConfigFileTimeToLive"
        assert self.failedUpdateJsonConfigFileTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonConfigFileTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileLifeCycleError"
        assert defaultErr.event == "failed update json config file time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonConfigFileTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonConfigFileTimeToLive):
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
            FailedUpdateJsonConfigFileTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonConfigFileTimeToLive.to_dict()
        createdError = FailedUpdateJsonConfigFileTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonConfigFileTimeToLive.to_json()
        createdError = FailedUpdateJsonConfigFileTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonConfigFileTimeToLive.to_bytes()
        createdError = FailedUpdateJsonConfigFileTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonConfigFileTimeToLive.set_target_from_file, self.failedUpdateJsonConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateJsonConfigFileTimeToLive.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileTimeToLive.targetId == 55
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassName == "CustomFile"
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassId == 12
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassCode == 0x120
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonConfigFileTimeToLive.targetId == 55
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonConfigFileTimeToLive.lock()
        assert self.failedUpdateJsonConfigFileTimeToLive.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonConfigFileTimeToLive.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonConfigFileTimeToLive.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonConfigFileTimeToLive.update({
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
        assert self.failedUpdateJsonConfigFileTimeToLive.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonConfigFileTimeToLive.targetFileName == "updated.json"
        assert self.failedUpdateJsonConfigFileTimeToLive.targetFileSize == 88
        assert self.failedUpdateJsonConfigFileTimeToLive.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonConfigFileTimeToLive.targetId == 43
        assert self.failedUpdateJsonConfigFileTimeToLive.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonConfigFileTimeToLive(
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
            event="failed update json config file time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTimeToLive_identity",
            description="instance of failed update json config file time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json config file time to live error_identity",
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
                FailedUpdateJsonConfigFileTimeToLive.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonConfigFileTimeToLive.__init_from_json__(instance.to_json()),
                FailedUpdateJsonConfigFileTimeToLive.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FileError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FailedUpdateFileTimeToLive)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonFileError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonFileLifeCycleError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FailedUpdateJsonFileTimeToLive)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, ConfigFileLifeCycleError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, FailedUpdateConfigFileTimeToLive)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileTimeToLive, JsonConfigFileLifeCycleError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFileTimeToLive.set_target_from_file, self.failedUpdateJsonConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateJsonConfigFileTimeToLive.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileTimeToLive.targetJsonIsValid == True
            assert self.failedUpdateJsonConfigFileTimeToLive.targetJsonRootType == "object"
            assert self.failedUpdateJsonConfigFileTimeToLive.targetJsonLength == 2

            checksum = self.failedUpdateJsonConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileTimeToLive.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileTimeToLive()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileTimeToLive) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileTimeToLive.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonConfigFileTimeToLive.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileTimeToLive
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

        for setTarget in (self.failedUpdateJsonConfigFileTimeToLive.set_target_from_file, self.failedUpdateJsonConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateJsonConfigFileTimeToLive.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileTimeToLive.targetConfigIsValid == True
            assert self.failedUpdateJsonConfigFileTimeToLive.targetConfigFormat == "json"
            assert self.failedUpdateJsonConfigFileTimeToLive.targetConfigIsComplete == True

            checksum = self.failedUpdateJsonConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileTimeToLive.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileTimeToLive()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileTimeToLive(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateJsonConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileTimeToLive, attrName)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileTimeToLive) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileTimeToLive.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateJsonConfigFileTimeToLive.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateJsonConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileTimeToLive
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateJsonConfigFileTimeToLive.to_dict()
        checksum = self.failedUpdateJsonConfigFileTimeToLive.checksum

        assert self.failedUpdateJsonConfigFileTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFileTimeToLive.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileTimeToLive.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileTimeToLive.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileTimeToLive, "to_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileTimeToLive.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileTimeToLive, "from_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileTimeToLive.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileTimeToLive, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonConfigFileTimeToLive.check_attributes_conformity() == False

        self.failedUpdateJsonConfigFileTimeToLive.lock()
        assert self.failedUpdateJsonConfigFileTimeToLive.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileTimeToLive.from_dict(data) == False