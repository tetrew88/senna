"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedDeserializeConfigFile import *

class Test_failedDeserializeConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeConfigFile

            attribute:
                failedDeserializeConfigFile: class to test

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
        self.failedDeserializeConfigFile = FailedDeserializeConfigFile(
            id=1,
            serializationFormat="json",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileSerializationError",
            event="failed deserialize config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeConfigFile, FailedDeserializeConfigFile)
        assert isinstance(self.failedDeserializeConfigFile, FileSerializationError)
        assert isinstance(self.failedDeserializeConfigFile, ClassSerializationError)
        assert isinstance(self.failedDeserializeConfigFile, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeConfigFile, ClassError)
        assert isinstance(self.failedDeserializeConfigFile, ConfigFileError)
        assert isinstance(self.failedDeserializeConfigFile, ConfigFileEvent)
        assert isinstance(self.failedDeserializeConfigFile, ClassEvent)
        assert isinstance(self.failedDeserializeConfigFile, Error)
        assert isinstance(self.failedDeserializeConfigFile, Event)
        assert isinstance(self.failedDeserializeConfigFile, MainClass)
        assert isinstance(self.failedDeserializeConfigFile, Exception)

        assert self.failedDeserializeConfigFile.id == 1
        assert self.failedDeserializeConfigFile.serializationFormat == "json"
        assert self.failedDeserializeConfigFile.targetId == 42
        assert self.failedDeserializeConfigFile.eventType == "configFileSerializationError"
        assert self.failedDeserializeConfigFile.event == "failed deserialize config file"
        assert self.failedDeserializeConfigFile.eventCode == 422
        assert self.failedDeserializeConfigFile.classType == "FailedDeserializeConfigFile"
        assert self.failedDeserializeConfigFile.className == "FailedDeserializeConfigFile"
        assert self.failedDeserializeConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileSerializationError"
        assert defaultErr.event == "failed deserialize config file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeConfigFile):
            raise defaultErr
        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeConfigFile.to_dict()
        createdError = FailedDeserializeConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeConfigFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "configFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeConfigFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeConfigFile.to_json()
        createdError = FailedDeserializeConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeConfigFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "configFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeConfigFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeConfigFile.to_bytes()
        createdError = FailedDeserializeConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeConfigFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "configFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeConfigFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedDeserializeConfigFile.set_target_from_file, self.failedDeserializeConfigFile.set_target_from_instance):
            self.failedDeserializeConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeConfigFile.targetId == 55
            assert self.failedDeserializeConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeConfigFile.targetClassName == "CustomFile"
            assert self.failedDeserializeConfigFile.targetClassId == 12
            assert self.failedDeserializeConfigFile.targetClassCode == 0x120
            assert self.failedDeserializeConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeConfigFile.targetFileName == sourceFile.fileName
            assert self.failedDeserializeConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeserializeConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDeserializeConfigFile.targetId == 55
            assert self.failedDeserializeConfigFile.targetFileSize == sourceFile.fileSize

        self.failedDeserializeConfigFile.lock()
        assert self.failedDeserializeConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedDeserializeConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeserializeConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeserializeConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeserializeConfigFile.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDeserializeConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedDeserializeConfigFile.targetFileName == "updated.toml"
        assert self.failedDeserializeConfigFile.targetFileSize == 88
        assert self.failedDeserializeConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeserializeConfigFile.targetId == 43
        assert self.failedDeserializeConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeConfigFile(
            serializationFormat="json_identity",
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
            eventType="fileSerializationError_identity",
            event="failed deserialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeFile_identity",
            description="instance of failed deserialize config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize config file error_identity",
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
                FailedDeserializeConfigFile.__init_from_dict__(instance.to_dict()),
                FailedDeserializeConfigFile.__init_from_json__(instance.to_json()),
                FailedDeserializeConfigFile.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDeserializeConfigFile, FileEvent)
        assert isinstance(self.failedDeserializeConfigFile, FileError)
        assert isinstance(self.failedDeserializeConfigFile, FileSerializationError)
        assert isinstance(self.failedDeserializeConfigFile, FailedDeserializeFile)
        assert isinstance(self.failedDeserializeConfigFile, ConfigFileEvent)
        assert isinstance(self.failedDeserializeConfigFile, ConfigFileError)
        assert isinstance(self.failedDeserializeConfigFile, ConfigFileSerializationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeserializeConfigFile.set_target_from_file, self.failedDeserializeConfigFile.set_target_from_instance):
            self.failedDeserializeConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeConfigFile.targetConfigIsValid == True
            assert self.failedDeserializeConfigFile.targetConfigFormat == "toml"
            assert self.failedDeserializeConfigFile.targetConfigIsComplete == True

            checksum = self.failedDeserializeConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedDeserializeConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedDeserializeConfigFile, attrName, newValue)
            assert getattr(self.failedDeserializeConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeConfigFile, attrName, badValue)

            assert getattr(self.failedDeserializeConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDeserializeConfigFile, attrName)
            assert getattr(self.failedDeserializeConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeConfigFile.check_attributes_conformity() == False
            assert self.failedDeserializeConfigFile.to_dict() == {}
            assert str(self.failedDeserializeConfigFile) == "class not conform"

            setattr(self.failedDeserializeConfigFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedDeserializeConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedDeserializeConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedDeserializeConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedDeserializeConfigFile.to_dict()
        checksum = self.failedDeserializeConfigFile.checksum

        assert self.failedDeserializeConfigFile.update("not_a_dict") == False
        assert self.failedDeserializeConfigFile.update({"unknownKey": 1}) == False
        assert self.failedDeserializeConfigFile.from_dict("not_a_dict") == False
        assert self.failedDeserializeConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedDeserializeConfigFile.checksum == checksum

        with mock.patch.object(FailedDeserializeFile, "to_dict", return_value=False):
            assert self.failedDeserializeConfigFile.to_dict() == {}
        with mock.patch.object(FailedDeserializeFile, "from_dict", return_value=False):
            assert self.failedDeserializeConfigFile.from_dict(data) == False
        with mock.patch.object(FailedDeserializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeserializeConfigFile.check_attributes_conformity() == False

        self.failedDeserializeConfigFile.lock()
        assert self.failedDeserializeConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedDeserializeConfigFile.from_dict(data) == False