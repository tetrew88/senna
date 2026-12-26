"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.incompatibleJsonConfigFileComparison import *

class Test_incompatibleJsonConfigFileComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleJsonConfigFileComparison

            attribute:
                incompatibleJsonConfigFileComparison: class to test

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
        self.incompatibleJsonConfigFileComparison = IncompatibleJsonConfigFileComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetFile",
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
            event="incompatible json config file comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleJsonConfigFileComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleJsonConfigFileComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleFileComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleJsonConfigFileComparison, IncompatibleJsonConfigFileComparison)
        assert isinstance(self.incompatibleJsonConfigFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ClassComparisonError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ClassError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonConfigFileError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonConfigFileEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ClassEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, Error)
        assert isinstance(self.incompatibleJsonConfigFileComparison, Event)
        assert isinstance(self.incompatibleJsonConfigFileComparison, MainClass)
        assert isinstance(self.incompatibleJsonConfigFileComparison, Exception)

        assert self.incompatibleJsonConfigFileComparison.id == 1
        assert self.incompatibleJsonConfigFileComparison.comparedId == 99
        assert self.incompatibleJsonConfigFileComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleJsonConfigFileComparison.targetId == 42
        assert self.incompatibleJsonConfigFileComparison.eventType == "jsonConfigFileComparisonError"
        assert self.incompatibleJsonConfigFileComparison.event == "incompatible json config file comparison"
        assert self.incompatibleJsonConfigFileComparison.eventCode == 422
        assert self.incompatibleJsonConfigFileComparison.classType == "IncompatibleJsonConfigFileComparison"
        assert self.incompatibleJsonConfigFileComparison.className == "IncompatibleJsonConfigFileComparison"
        assert self.incompatibleJsonConfigFileComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleJsonConfigFileComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileComparisonError"
        assert defaultErr.event == "incompatible json config file comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleJsonConfigFileComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleJsonConfigFileComparison):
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
            IncompatibleJsonConfigFileComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleJsonConfigFileComparison.to_dict()
        createdError = IncompatibleJsonConfigFileComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleJsonConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonConfigFileComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleJsonConfigFileComparison.to_json()
        createdError = IncompatibleJsonConfigFileComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleJsonConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonConfigFileComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleJsonConfigFileComparison.to_bytes()
        createdError = IncompatibleJsonConfigFileComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleJsonConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonConfigFileComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.incompatibleJsonConfigFileComparison.set_target_from_file, self.incompatibleJsonConfigFileComparison.set_target_from_instance):
            self.incompatibleJsonConfigFileComparison.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonConfigFileComparison.targetId == 55
            assert self.incompatibleJsonConfigFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonConfigFileComparison.targetClassName == "CustomFile"
            assert self.incompatibleJsonConfigFileComparison.targetClassId == 12
            assert self.incompatibleJsonConfigFileComparison.targetClassCode == 0x120
            assert self.incompatibleJsonConfigFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonConfigFileComparison.targetFileName == sourceFile.fileName
            assert self.incompatibleJsonConfigFileComparison.targetFileSize == sourceFile.fileSize
            assert self.incompatibleJsonConfigFileComparison.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.incompatibleJsonConfigFileComparison.targetId == 55
            assert self.incompatibleJsonConfigFileComparison.targetFileSize == sourceFile.fileSize

        self.incompatibleJsonConfigFileComparison.lock()
        assert self.incompatibleJsonConfigFileComparison.set_target_from_file(sourceFile) == False
        assert self.incompatibleJsonConfigFileComparison.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.incompatibleJsonConfigFileComparison.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = IncompatibleJsonConfigFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.incompatibleJsonConfigFileComparison.update({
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
        assert self.incompatibleJsonConfigFileComparison.targetFilePath == "data/updated.json"
        assert self.incompatibleJsonConfigFileComparison.targetFileName == "updated.json"
        assert self.incompatibleJsonConfigFileComparison.targetFileSize == 88
        assert self.incompatibleJsonConfigFileComparison.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.incompatibleJsonConfigFileComparison.targetId == 43
        assert self.incompatibleJsonConfigFileComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleJsonConfigFileComparison(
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
            event="incompatible json config file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible json config file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible json config file comparison error_identity",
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
                IncompatibleJsonConfigFileComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleJsonConfigFileComparison.__init_from_json__(instance.to_json()),
                IncompatibleJsonConfigFileComparison.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.incompatibleJsonConfigFileComparison, FileEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, FileError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, IncompatibleFileComparison)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonFileEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonFileError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonFileComparisonError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, IncompatibleJsonFileComparison)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ConfigFileEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ConfigFileError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, ConfigFileComparisonError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, IncompatibleConfigFileComparison)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonConfigFileEvent)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonConfigFileError)
        assert isinstance(self.incompatibleJsonConfigFileComparison, JsonConfigFileComparisonError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.incompatibleJsonConfigFileComparison.set_target_from_file, self.incompatibleJsonConfigFileComparison.set_target_from_instance):
            self.incompatibleJsonConfigFileComparison.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonConfigFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonConfigFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonConfigFileComparison.targetJsonIsValid == True
            assert self.incompatibleJsonConfigFileComparison.targetJsonRootType == "object"
            assert self.incompatibleJsonConfigFileComparison.targetJsonLength == 2

            checksum = self.incompatibleJsonConfigFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleJsonConfigFileComparison.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = IncompatibleJsonConfigFileComparison()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.incompatibleJsonConfigFileComparison, attrName, newValue)
            assert getattr(self.incompatibleJsonConfigFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleJsonConfigFileComparison, attrName, badValue)

            assert getattr(self.incompatibleJsonConfigFileComparison, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.incompatibleJsonConfigFileComparison, attrName)
            assert getattr(self.incompatibleJsonConfigFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleJsonConfigFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleJsonConfigFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleJsonConfigFileComparison.check_attributes_conformity() == False
            assert self.incompatibleJsonConfigFileComparison.to_dict() == {}
            assert str(self.incompatibleJsonConfigFileComparison) == "class not conform"

            setattr(self.incompatibleJsonConfigFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleJsonConfigFileComparison.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.incompatibleJsonConfigFileComparison.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.incompatibleJsonConfigFileComparison.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = IncompatibleJsonConfigFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleJsonConfigFileComparison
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

        for setTarget in (self.incompatibleJsonConfigFileComparison.set_target_from_file, self.incompatibleJsonConfigFileComparison.set_target_from_instance):
            self.incompatibleJsonConfigFileComparison.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonConfigFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonConfigFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonConfigFileComparison.targetConfigIsValid == True
            assert self.incompatibleJsonConfigFileComparison.targetConfigFormat == "json"
            assert self.incompatibleJsonConfigFileComparison.targetConfigIsComplete == True

            checksum = self.incompatibleJsonConfigFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleJsonConfigFileComparison.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = IncompatibleJsonConfigFileComparison()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            IncompatibleJsonConfigFileComparison(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.incompatibleJsonConfigFileComparison, attrName, newValue)
            assert getattr(self.incompatibleJsonConfigFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleJsonConfigFileComparison, attrName, badValue)

            assert getattr(self.incompatibleJsonConfigFileComparison, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.incompatibleJsonConfigFileComparison, attrName)
            assert getattr(self.incompatibleJsonConfigFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleJsonConfigFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleJsonConfigFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleJsonConfigFileComparison.check_attributes_conformity() == False
            assert self.incompatibleJsonConfigFileComparison.to_dict() == {}
            assert str(self.incompatibleJsonConfigFileComparison) == "class not conform"

            setattr(self.incompatibleJsonConfigFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleJsonConfigFileComparison.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.incompatibleJsonConfigFileComparison.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.incompatibleJsonConfigFileComparison.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = IncompatibleJsonConfigFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleJsonConfigFileComparison
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.incompatibleJsonConfigFileComparison.to_dict()
        checksum = self.incompatibleJsonConfigFileComparison.checksum

        assert self.incompatibleJsonConfigFileComparison.update("not_a_dict") == False
        assert self.incompatibleJsonConfigFileComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleJsonConfigFileComparison.from_dict("not_a_dict") == False
        assert self.incompatibleJsonConfigFileComparison.from_dict({"targetConfigIsValid": False}) == False
        assert self.incompatibleJsonConfigFileComparison.checksum == checksum

        with mock.patch.object(IncompatibleJsonFileComparison, "to_dict", return_value=False):
            assert self.incompatibleJsonConfigFileComparison.to_dict() == {}
        with mock.patch.object(IncompatibleJsonFileComparison, "from_dict", return_value=False):
            assert self.incompatibleJsonConfigFileComparison.from_dict(data) == False
        with mock.patch.object(IncompatibleJsonFileComparison, "check_attributes_conformity", return_value=False):
            assert self.incompatibleJsonConfigFileComparison.check_attributes_conformity() == False

        self.incompatibleJsonConfigFileComparison.lock()
        assert self.incompatibleJsonConfigFileComparison.update({"targetConfigIsValid": False}) == False
        assert self.incompatibleJsonConfigFileComparison.from_dict(data) == False