"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExecutability import *

class Test_failedCheckJsonConfigFileExecutability_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileExecutability

            attribute:
                failedCheckJsonConfigFileExecutability: class to test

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
        self.failedCheckJsonConfigFileExecutability = FailedCheckJsonConfigFileExecutability(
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
            event="failed check json config file executability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonConfigFileExecutability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonConfigFileExecutability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileExecutabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FailedCheckJsonConfigFileExecutability)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ClassAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ClassError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ClassEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, Error)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, Event)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, MainClass)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, Exception)

        assert self.failedCheckJsonConfigFileExecutability.id == 1
        assert self.failedCheckJsonConfigFileExecutability.accessorName == "testAccessor"
        assert self.failedCheckJsonConfigFileExecutability.accessType == "check"
        assert self.failedCheckJsonConfigFileExecutability.targetId == 42
        assert self.failedCheckJsonConfigFileExecutability.eventType == "jsonConfigFileInformationError"
        assert self.failedCheckJsonConfigFileExecutability.event == "failed check json config file executability"
        assert self.failedCheckJsonConfigFileExecutability.eventCode == 500
        assert self.failedCheckJsonConfigFileExecutability.classType == "FailedCheckJsonConfigFileExecutability"
        assert self.failedCheckJsonConfigFileExecutability.className == "FailedCheckJsonConfigFileExecutability"
        assert self.failedCheckJsonConfigFileExecutability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonConfigFileExecutability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed check json config file executability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonConfigFileExecutability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonConfigFileExecutability):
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
            FailedCheckJsonConfigFileExecutability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonConfigFileExecutability.to_dict()
        createdError = FailedCheckJsonConfigFileExecutability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonConfigFileExecutability)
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
            FailedCheckJsonConfigFileExecutability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExecutability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonConfigFileExecutability.to_json()
        createdError = FailedCheckJsonConfigFileExecutability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonConfigFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExecutability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonConfigFileExecutability.to_bytes()
        createdError = FailedCheckJsonConfigFileExecutability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonConfigFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExecutability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonConfigFileExecutability.set_target_from_file, self.failedCheckJsonConfigFileExecutability.set_target_from_instance):
            self.failedCheckJsonConfigFileExecutability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExecutability.targetId == 55
            assert self.failedCheckJsonConfigFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExecutability.targetClassName == "CustomFile"
            assert self.failedCheckJsonConfigFileExecutability.targetClassId == 12
            assert self.failedCheckJsonConfigFileExecutability.targetClassCode == 0x120
            assert self.failedCheckJsonConfigFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExecutability.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonConfigFileExecutability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonConfigFileExecutability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonConfigFileExecutability.targetId == 55
            assert self.failedCheckJsonConfigFileExecutability.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonConfigFileExecutability.lock()
        assert self.failedCheckJsonConfigFileExecutability.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonConfigFileExecutability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonConfigFileExecutability.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonConfigFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonConfigFileExecutability.update({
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
        assert self.failedCheckJsonConfigFileExecutability.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonConfigFileExecutability.targetFileName == "updated.json"
        assert self.failedCheckJsonConfigFileExecutability.targetFileSize == 88
        assert self.failedCheckJsonConfigFileExecutability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonConfigFileExecutability.targetId == 43
        assert self.failedCheckJsonConfigFileExecutability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonConfigFileExecutability(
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
            event="failed check json config file executability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExecutability_identity",
            description="instance of failed check json config file executability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExecutability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json config file executability error_identity",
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
                FailedCheckJsonConfigFileExecutability.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonConfigFileExecutability.__init_from_json__(instance.to_json()),
                FailedCheckJsonConfigFileExecutability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FailedCheckFileExecutability)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonFileError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FailedCheckJsonFileExecutability)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, ConfigFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, FailedCheckConfigFileExecutability)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExecutability, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonConfigFileExecutability.set_target_from_file, self.failedCheckJsonConfigFileExecutability.set_target_from_instance):
            self.failedCheckJsonConfigFileExecutability.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExecutability.targetJsonIsValid == True
            assert self.failedCheckJsonConfigFileExecutability.targetJsonRootType == "object"
            assert self.failedCheckJsonConfigFileExecutability.targetJsonLength == 2

            checksum = self.failedCheckJsonConfigFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileExecutability.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonConfigFileExecutability()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonConfigFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileExecutability, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileExecutability, attrName)
            assert getattr(self.failedCheckJsonConfigFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileExecutability.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileExecutability) == "class not conform"

            setattr(self.failedCheckJsonConfigFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileExecutability.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileExecutability.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonConfigFileExecutability.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonConfigFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileExecutability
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

        for setTarget in (self.failedCheckJsonConfigFileExecutability.set_target_from_file, self.failedCheckJsonConfigFileExecutability.set_target_from_instance):
            self.failedCheckJsonConfigFileExecutability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExecutability.targetConfigIsValid == True
            assert self.failedCheckJsonConfigFileExecutability.targetConfigFormat == "json"
            assert self.failedCheckJsonConfigFileExecutability.targetConfigIsComplete == True

            checksum = self.failedCheckJsonConfigFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileExecutability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckJsonConfigFileExecutability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExecutability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckJsonConfigFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileExecutability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileExecutability, attrName)
            assert getattr(self.failedCheckJsonConfigFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileExecutability.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileExecutability) == "class not conform"

            setattr(self.failedCheckJsonConfigFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileExecutability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileExecutability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckJsonConfigFileExecutability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckJsonConfigFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileExecutability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckJsonConfigFileExecutability.to_dict()
        checksum = self.failedCheckJsonConfigFileExecutability.checksum

        assert self.failedCheckJsonConfigFileExecutability.update("not_a_dict") == False
        assert self.failedCheckJsonConfigFileExecutability.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonConfigFileExecutability.from_dict("not_a_dict") == False
        assert self.failedCheckJsonConfigFileExecutability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileExecutability.checksum == checksum

        with mock.patch.object(FailedCheckJsonFileExecutability, "to_dict", return_value=False):
            assert self.failedCheckJsonConfigFileExecutability.to_dict() == {}
        with mock.patch.object(FailedCheckJsonFileExecutability, "from_dict", return_value=False):
            assert self.failedCheckJsonConfigFileExecutability.from_dict(data) == False
        with mock.patch.object(FailedCheckJsonFileExecutability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonConfigFileExecutability.check_attributes_conformity() == False

        self.failedCheckJsonConfigFileExecutability.lock()
        assert self.failedCheckJsonConfigFileExecutability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileExecutability.from_dict(data) == False