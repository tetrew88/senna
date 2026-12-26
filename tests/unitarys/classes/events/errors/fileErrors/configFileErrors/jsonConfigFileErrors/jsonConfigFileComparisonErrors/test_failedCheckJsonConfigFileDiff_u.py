"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileDiff import *

class Test_failedCheckJsonConfigFileDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileDiff

            attribute:
                failedCheckJsonConfigFileDiff: class to test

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
        self.failedCheckJsonConfigFileDiff = FailedCheckJsonConfigFileDiff(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="jsonConfigFileComparisonError",
            event="failed check json config file diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonConfigFileDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonConfigFileDiff",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileDiffTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonConfigFileDiff, FailedCheckJsonConfigFileDiff)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ClassComparisonError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ClassError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ClassEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, Error)
        assert isinstance(self.failedCheckJsonConfigFileDiff, Event)
        assert isinstance(self.failedCheckJsonConfigFileDiff, MainClass)
        assert isinstance(self.failedCheckJsonConfigFileDiff, Exception)

        assert self.failedCheckJsonConfigFileDiff.id == 1
        assert self.failedCheckJsonConfigFileDiff.comparedId == 99
        assert self.failedCheckJsonConfigFileDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckJsonConfigFileDiff.targetId == 42
        assert self.failedCheckJsonConfigFileDiff.eventType == "jsonConfigFileComparisonError"
        assert self.failedCheckJsonConfigFileDiff.event == "failed check json config file diff"
        assert self.failedCheckJsonConfigFileDiff.eventCode == 500
        assert self.failedCheckJsonConfigFileDiff.classType == "FailedCheckJsonConfigFileDiff"
        assert self.failedCheckJsonConfigFileDiff.className == "FailedCheckJsonConfigFileDiff"
        assert self.failedCheckJsonConfigFileDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonConfigFileDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileComparisonError"
        assert defaultErr.event == "failed check json config file diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonConfigFileDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonConfigFileDiff):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            FailedCheckJsonConfigFileDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonConfigFileDiff.to_dict()
        createdError = FailedCheckJsonConfigFileDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonConfigFileDiff.to_json()
        createdError = FailedCheckJsonConfigFileDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonConfigFileDiff.to_bytes()
        createdError = FailedCheckJsonConfigFileDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonConfigFileDiff.set_target_from_file, self.failedCheckJsonConfigFileDiff.set_target_from_instance):
            self.failedCheckJsonConfigFileDiff.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileDiff.targetId == 55
            assert self.failedCheckJsonConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileDiff.targetClassName == "CustomFile"
            assert self.failedCheckJsonConfigFileDiff.targetClassId == 12
            assert self.failedCheckJsonConfigFileDiff.targetClassCode == 0x120
            assert self.failedCheckJsonConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileDiff.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonConfigFileDiff.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonConfigFileDiff.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonConfigFileDiff.targetId == 55
            assert self.failedCheckJsonConfigFileDiff.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonConfigFileDiff.lock()
        assert self.failedCheckJsonConfigFileDiff.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonConfigFileDiff.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonConfigFileDiff.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonConfigFileDiff.update({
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
        assert self.failedCheckJsonConfigFileDiff.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonConfigFileDiff.targetFileName == "updated.json"
        assert self.failedCheckJsonConfigFileDiff.targetFileSize == 88
        assert self.failedCheckJsonConfigFileDiff.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonConfigFileDiff.targetId == 43
        assert self.failedCheckJsonConfigFileDiff.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonConfigFileDiff(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="failed check json config file diff_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileDiff_identity",
            description="instance of failed check json config file diff error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileDiff_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json config file diff error_identity",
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
                FailedCheckJsonConfigFileDiff.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonConfigFileDiff.__init_from_json__(instance.to_json()),
                FailedCheckJsonConfigFileDiff.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonConfigFileDiff, FileEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FileError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FailedCheckFileDiff)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonFileError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonFileComparisonError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FailedCheckJsonFileDiff)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, ConfigFileComparisonError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, FailedCheckConfigFileDiff)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileDiff, JsonConfigFileComparisonError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonConfigFileDiff.set_target_from_file, self.failedCheckJsonConfigFileDiff.set_target_from_instance):
            self.failedCheckJsonConfigFileDiff.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileDiff.targetJsonIsValid == True
            assert self.failedCheckJsonConfigFileDiff.targetJsonRootType == "object"
            assert self.failedCheckJsonConfigFileDiff.targetJsonLength == 2

            checksum = self.failedCheckJsonConfigFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileDiff.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonConfigFileDiff()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonConfigFileDiff, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileDiff, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileDiff, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileDiff, attrName)
            assert getattr(self.failedCheckJsonConfigFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileDiff.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileDiff.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileDiff) == "class not conform"

            setattr(self.failedCheckJsonConfigFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileDiff.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileDiff.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonConfigFileDiff.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileDiff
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

        for setTarget in (self.failedCheckJsonConfigFileDiff.set_target_from_file, self.failedCheckJsonConfigFileDiff.set_target_from_instance):
            self.failedCheckJsonConfigFileDiff.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileDiff.targetConfigIsValid == True
            assert self.failedCheckJsonConfigFileDiff.targetConfigFormat == "json"
            assert self.failedCheckJsonConfigFileDiff.targetConfigIsComplete == True

            checksum = self.failedCheckJsonConfigFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileDiff.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckJsonConfigFileDiff()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileDiff(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckJsonConfigFileDiff, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileDiff, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileDiff, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileDiff, attrName)
            assert getattr(self.failedCheckJsonConfigFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileDiff.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileDiff.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileDiff) == "class not conform"

            setattr(self.failedCheckJsonConfigFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileDiff.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileDiff.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckJsonConfigFileDiff.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckJsonConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileDiff
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckJsonConfigFileDiff.to_dict()
        checksum = self.failedCheckJsonConfigFileDiff.checksum

        assert self.failedCheckJsonConfigFileDiff.update("not_a_dict") == False
        assert self.failedCheckJsonConfigFileDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonConfigFileDiff.from_dict("not_a_dict") == False
        assert self.failedCheckJsonConfigFileDiff.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileDiff.checksum == checksum

        with mock.patch.object(FailedCheckJsonFileDiff, "to_dict", return_value=False):
            assert self.failedCheckJsonConfigFileDiff.to_dict() == {}
        with mock.patch.object(FailedCheckJsonFileDiff, "from_dict", return_value=False):
            assert self.failedCheckJsonConfigFileDiff.from_dict(data) == False
        with mock.patch.object(FailedCheckJsonFileDiff, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonConfigFileDiff.check_attributes_conformity() == False

        self.failedCheckJsonConfigFileDiff.lock()
        assert self.failedCheckJsonConfigFileDiff.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileDiff.from_dict(data) == False