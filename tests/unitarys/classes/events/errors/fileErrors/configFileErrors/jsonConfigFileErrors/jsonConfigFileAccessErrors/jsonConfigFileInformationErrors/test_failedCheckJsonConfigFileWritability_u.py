"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileWritability import *

class Test_failedCheckJsonConfigFileWritability_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileWritability

            attribute:
                failedCheckJsonConfigFileWritability: class to test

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
        self.failedCheckJsonConfigFileWritability = FailedCheckJsonConfigFileWritability(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check json config file writability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonConfigFileWritability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonConfigFileWritability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileWritabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonConfigFileWritability, FailedCheckJsonConfigFileWritability)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ClassAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ClassError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ClassEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, Error)
        assert isinstance(self.failedCheckJsonConfigFileWritability, Event)
        assert isinstance(self.failedCheckJsonConfigFileWritability, MainClass)
        assert isinstance(self.failedCheckJsonConfigFileWritability, Exception)

        assert self.failedCheckJsonConfigFileWritability.id == 1
        assert self.failedCheckJsonConfigFileWritability.accessorName == "testAccessor"
        assert self.failedCheckJsonConfigFileWritability.accessType == "check"
        assert self.failedCheckJsonConfigFileWritability.targetId == 42
        assert self.failedCheckJsonConfigFileWritability.eventType == "jsonConfigFileInformationError"
        assert self.failedCheckJsonConfigFileWritability.event == "failed check json config file writability"
        assert self.failedCheckJsonConfigFileWritability.eventCode == 500
        assert self.failedCheckJsonConfigFileWritability.classType == "FailedCheckJsonConfigFileWritability"
        assert self.failedCheckJsonConfigFileWritability.className == "FailedCheckJsonConfigFileWritability"
        assert self.failedCheckJsonConfigFileWritability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonConfigFileWritability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed check json config file writability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonConfigFileWritability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonConfigFileWritability):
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
            FailedCheckJsonConfigFileWritability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonConfigFileWritability.to_dict()
        createdError = FailedCheckJsonConfigFileWritability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonConfigFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileWritability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonConfigFileWritability.to_json()
        createdError = FailedCheckJsonConfigFileWritability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonConfigFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileWritability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonConfigFileWritability.to_bytes()
        createdError = FailedCheckJsonConfigFileWritability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonConfigFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileWritability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonConfigFileWritability.set_target_from_file, self.failedCheckJsonConfigFileWritability.set_target_from_instance):
            self.failedCheckJsonConfigFileWritability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileWritability.targetId == 55
            assert self.failedCheckJsonConfigFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileWritability.targetClassName == "CustomFile"
            assert self.failedCheckJsonConfigFileWritability.targetClassId == 12
            assert self.failedCheckJsonConfigFileWritability.targetClassCode == 0x120
            assert self.failedCheckJsonConfigFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileWritability.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonConfigFileWritability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonConfigFileWritability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonConfigFileWritability.targetId == 55
            assert self.failedCheckJsonConfigFileWritability.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonConfigFileWritability.lock()
        assert self.failedCheckJsonConfigFileWritability.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonConfigFileWritability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonConfigFileWritability.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonConfigFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonConfigFileWritability.update({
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
        assert self.failedCheckJsonConfigFileWritability.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonConfigFileWritability.targetFileName == "updated.json"
        assert self.failedCheckJsonConfigFileWritability.targetFileSize == 88
        assert self.failedCheckJsonConfigFileWritability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonConfigFileWritability.targetId == 43
        assert self.failedCheckJsonConfigFileWritability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonConfigFileWritability(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check json config file writability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileWritability_identity",
            description="instance of failed check json config file writability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileWritability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json config file writability error_identity",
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
                FailedCheckJsonConfigFileWritability.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonConfigFileWritability.__init_from_json__(instance.to_json()),
                FailedCheckJsonConfigFileWritability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FailedCheckFileWritability)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonFileError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FailedCheckJsonFileWritability)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, ConfigFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, FailedCheckConfigFileWritability)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileWritability, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonConfigFileWritability.set_target_from_file, self.failedCheckJsonConfigFileWritability.set_target_from_instance):
            self.failedCheckJsonConfigFileWritability.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileWritability.targetJsonIsValid == True
            assert self.failedCheckJsonConfigFileWritability.targetJsonRootType == "object"
            assert self.failedCheckJsonConfigFileWritability.targetJsonLength == 2

            checksum = self.failedCheckJsonConfigFileWritability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileWritability.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonConfigFileWritability()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonConfigFileWritability, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileWritability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileWritability, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileWritability, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileWritability, attrName)
            assert getattr(self.failedCheckJsonConfigFileWritability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileWritability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileWritability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileWritability.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileWritability.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileWritability) == "class not conform"

            setattr(self.failedCheckJsonConfigFileWritability, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileWritability.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileWritability.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonConfigFileWritability.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonConfigFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileWritability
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

        for setTarget in (self.failedCheckJsonConfigFileWritability.set_target_from_file, self.failedCheckJsonConfigFileWritability.set_target_from_instance):
            self.failedCheckJsonConfigFileWritability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileWritability.targetConfigIsValid == True
            assert self.failedCheckJsonConfigFileWritability.targetConfigFormat == "json"
            assert self.failedCheckJsonConfigFileWritability.targetConfigIsComplete == True

            checksum = self.failedCheckJsonConfigFileWritability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileWritability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckJsonConfigFileWritability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileWritability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckJsonConfigFileWritability, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileWritability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileWritability, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileWritability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileWritability, attrName)
            assert getattr(self.failedCheckJsonConfigFileWritability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileWritability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileWritability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileWritability.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileWritability.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileWritability) == "class not conform"

            setattr(self.failedCheckJsonConfigFileWritability, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileWritability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileWritability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckJsonConfigFileWritability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckJsonConfigFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileWritability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckJsonConfigFileWritability.to_dict()
        checksum = self.failedCheckJsonConfigFileWritability.checksum

        assert self.failedCheckJsonConfigFileWritability.update("not_a_dict") == False
        assert self.failedCheckJsonConfigFileWritability.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonConfigFileWritability.from_dict("not_a_dict") == False
        assert self.failedCheckJsonConfigFileWritability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileWritability.checksum == checksum

        with mock.patch.object(FailedCheckJsonFileWritability, "to_dict", return_value=False):
            assert self.failedCheckJsonConfigFileWritability.to_dict() == {}
        with mock.patch.object(FailedCheckJsonFileWritability, "from_dict", return_value=False):
            assert self.failedCheckJsonConfigFileWritability.from_dict(data) == False
        with mock.patch.object(FailedCheckJsonFileWritability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonConfigFileWritability.check_attributes_conformity() == False

        self.failedCheckJsonConfigFileWritability.lock()
        assert self.failedCheckJsonConfigFileWritability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileWritability.from_dict(data) == False