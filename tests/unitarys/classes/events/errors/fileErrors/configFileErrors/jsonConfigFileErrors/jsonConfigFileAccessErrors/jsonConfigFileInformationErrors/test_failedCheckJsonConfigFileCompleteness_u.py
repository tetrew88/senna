"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileCompleteness import *

class Test_failedCheckJsonConfigFileCompleteness_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileCompleteness

            attribute:
                failedCheckJsonConfigFileCompleteness: class to test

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
        self.failedCheckJsonConfigFileCompleteness = FailedCheckJsonConfigFileCompleteness(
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
            event="failed check json config file completeness",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonConfigFileCompleteness",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonConfigFileCompleteness",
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
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FailedCheckJsonConfigFileCompleteness)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ClassAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ClassError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ClassEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, Error)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, Event)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, MainClass)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, Exception)

        assert self.failedCheckJsonConfigFileCompleteness.id == 1
        assert self.failedCheckJsonConfigFileCompleteness.accessorName == "testAccessor"
        assert self.failedCheckJsonConfigFileCompleteness.accessType == "check"
        assert self.failedCheckJsonConfigFileCompleteness.targetId == 42
        assert self.failedCheckJsonConfigFileCompleteness.eventType == "jsonConfigFileInformationError"
        assert self.failedCheckJsonConfigFileCompleteness.event == "failed check json config file completeness"
        assert self.failedCheckJsonConfigFileCompleteness.eventCode == 500
        assert self.failedCheckJsonConfigFileCompleteness.classType == "FailedCheckJsonConfigFileCompleteness"
        assert self.failedCheckJsonConfigFileCompleteness.className == "FailedCheckJsonConfigFileCompleteness"
        assert self.failedCheckJsonConfigFileCompleteness.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonConfigFileCompleteness(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed check json config file completeness"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonConfigFileCompleteness"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonConfigFileCompleteness):
            raise defaultErr
        with self.assertRaises(JsonConfigFileInformationError):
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
            FailedCheckJsonConfigFileCompleteness(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonConfigFileCompleteness.to_dict()
        createdError = FailedCheckJsonConfigFileCompleteness.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonConfigFileCompleteness)
        assert isinstance(createdError, JsonConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileCompleteness.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonConfigFileCompleteness.to_json()
        createdError = FailedCheckJsonConfigFileCompleteness.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonConfigFileCompleteness)
        assert isinstance(createdError, JsonConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileCompleteness.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonConfigFileCompleteness.to_bytes()
        createdError = FailedCheckJsonConfigFileCompleteness.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonConfigFileCompleteness)
        assert isinstance(createdError, JsonConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileCompleteness.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonConfigFileCompleteness.set_target_from_file, self.failedCheckJsonConfigFileCompleteness.set_target_from_instance):
            self.failedCheckJsonConfigFileCompleteness.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileCompleteness.targetId == 55
            assert self.failedCheckJsonConfigFileCompleteness.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileCompleteness.targetClassName == "CustomFile"
            assert self.failedCheckJsonConfigFileCompleteness.targetClassId == 12
            assert self.failedCheckJsonConfigFileCompleteness.targetClassCode == 0x120
            assert self.failedCheckJsonConfigFileCompleteness.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileCompleteness.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonConfigFileCompleteness.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonConfigFileCompleteness.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonConfigFileCompleteness.targetId == 55
            assert self.failedCheckJsonConfigFileCompleteness.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonConfigFileCompleteness.lock()
        assert self.failedCheckJsonConfigFileCompleteness.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonConfigFileCompleteness.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonConfigFileCompleteness.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonConfigFileCompleteness(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonConfigFileCompleteness.update({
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
        assert self.failedCheckJsonConfigFileCompleteness.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonConfigFileCompleteness.targetFileName == "updated.json"
        assert self.failedCheckJsonConfigFileCompleteness.targetFileSize == 88
        assert self.failedCheckJsonConfigFileCompleteness.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonConfigFileCompleteness.targetId == 43
        assert self.failedCheckJsonConfigFileCompleteness.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonConfigFileCompleteness(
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
            event="failed check json config file completeness_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check json config file completeness error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json config file completeness error_identity",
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
                FailedCheckJsonConfigFileCompleteness.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonConfigFileCompleteness.__init_from_json__(instance.to_json()),
                FailedCheckJsonConfigFileCompleteness.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FileEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FileError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, ConfigFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, FailedCheckConfigFileCompleteness)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonFileError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileCompleteness, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonConfigFileCompleteness.set_target_from_file, self.failedCheckJsonConfigFileCompleteness.set_target_from_instance):
            self.failedCheckJsonConfigFileCompleteness.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileCompleteness.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileCompleteness.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileCompleteness.targetJsonIsValid == True
            assert self.failedCheckJsonConfigFileCompleteness.targetJsonRootType == "object"
            assert self.failedCheckJsonConfigFileCompleteness.targetJsonLength == 2

            checksum = self.failedCheckJsonConfigFileCompleteness.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileCompleteness.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonConfigFileCompleteness()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonConfigFileCompleteness, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileCompleteness, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileCompleteness, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileCompleteness, attrName)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileCompleteness, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileCompleteness.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileCompleteness.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileCompleteness) == "class not conform"

            setattr(self.failedCheckJsonConfigFileCompleteness, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileCompleteness.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileCompleteness.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonConfigFileCompleteness.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonConfigFileCompleteness(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileCompleteness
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

        for setTarget in (self.failedCheckJsonConfigFileCompleteness.set_target_from_file, self.failedCheckJsonConfigFileCompleteness.set_target_from_instance):
            self.failedCheckJsonConfigFileCompleteness.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileCompleteness.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileCompleteness.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileCompleteness.targetConfigIsValid == True
            assert self.failedCheckJsonConfigFileCompleteness.targetConfigFormat == "json"
            assert self.failedCheckJsonConfigFileCompleteness.targetConfigIsComplete == True

            checksum = self.failedCheckJsonConfigFileCompleteness.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileCompleteness.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckJsonConfigFileCompleteness()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileCompleteness(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckJsonConfigFileCompleteness, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileCompleteness, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileCompleteness, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileCompleteness, attrName)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileCompleteness, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileCompleteness, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileCompleteness.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileCompleteness.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileCompleteness) == "class not conform"

            setattr(self.failedCheckJsonConfigFileCompleteness, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileCompleteness.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileCompleteness.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckJsonConfigFileCompleteness.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckJsonConfigFileCompleteness(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileCompleteness
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedCheckJsonConfigFileCompleteness.to_dict()
        checksum = self.failedCheckJsonConfigFileCompleteness.checksum

        assert self.failedCheckJsonConfigFileCompleteness.update("not_a_dict") == False
        assert self.failedCheckJsonConfigFileCompleteness.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonConfigFileCompleteness.from_dict("not_a_dict") == False
        assert self.failedCheckJsonConfigFileCompleteness.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonConfigFileCompleteness.checksum == checksum

        with mock.patch.object(FailedCheckConfigFileCompleteness, "to_dict", return_value=False):
            assert self.failedCheckJsonConfigFileCompleteness.to_dict() == {}
        with mock.patch.object(FailedCheckConfigFileCompleteness, "from_dict", return_value=False):
            assert self.failedCheckJsonConfigFileCompleteness.from_dict(data) == False
        with mock.patch.object(FailedCheckConfigFileCompleteness, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonConfigFileCompleteness.check_attributes_conformity() == False

        self.failedCheckJsonConfigFileCompleteness.lock()
        assert self.failedCheckJsonConfigFileCompleteness.update({"targetJsonIsValid": False}) == False
        assert self.failedCheckJsonConfigFileCompleteness.from_dict(data) == False