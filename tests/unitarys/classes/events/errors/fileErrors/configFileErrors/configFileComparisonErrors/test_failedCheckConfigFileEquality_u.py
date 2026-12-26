"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileEquality import *

class Test_failedCheckConfigFileEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileEquality

            attribute:
                failedCheckConfigFileEquality: class to test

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
        self.failedCheckConfigFileEquality = FailedCheckConfigFileEquality(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="configFileComparisonError",
            event="failed check config file equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckConfigFileEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckConfigFileEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckConfigFileEquality, FailedCheckConfigFileEquality)
        assert isinstance(self.failedCheckConfigFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckConfigFileEquality, ClassComparisonError)
        assert isinstance(self.failedCheckConfigFileEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckConfigFileEquality, ClassError)
        assert isinstance(self.failedCheckConfigFileEquality, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileEquality, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileEquality, ClassEvent)
        assert isinstance(self.failedCheckConfigFileEquality, Error)
        assert isinstance(self.failedCheckConfigFileEquality, Event)
        assert isinstance(self.failedCheckConfigFileEquality, MainClass)
        assert isinstance(self.failedCheckConfigFileEquality, Exception)

        assert self.failedCheckConfigFileEquality.id == 1
        assert self.failedCheckConfigFileEquality.comparedId == 99
        assert self.failedCheckConfigFileEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckConfigFileEquality.targetId == 42
        assert self.failedCheckConfigFileEquality.eventType == "configFileComparisonError"
        assert self.failedCheckConfigFileEquality.event == "failed check config file equality"
        assert self.failedCheckConfigFileEquality.eventCode == 500
        assert self.failedCheckConfigFileEquality.classType == "FailedCheckConfigFileEquality"
        assert self.failedCheckConfigFileEquality.className == "FailedCheckConfigFileEquality"
        assert self.failedCheckConfigFileEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckConfigFileEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileComparisonError"
        assert defaultErr.event == "failed check config file equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckConfigFileEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckConfigFileEquality):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            FailedCheckConfigFileEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckConfigFileEquality.to_dict()
        createdError = FailedCheckConfigFileEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckConfigFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckConfigFileEquality.to_json()
        createdError = FailedCheckConfigFileEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckConfigFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckConfigFileEquality.to_bytes()
        createdError = FailedCheckConfigFileEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckConfigFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckConfigFileEquality.set_target_from_file, self.failedCheckConfigFileEquality.set_target_from_instance):
            self.failedCheckConfigFileEquality.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileEquality.targetId == 55
            assert self.failedCheckConfigFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileEquality.targetClassName == "CustomFile"
            assert self.failedCheckConfigFileEquality.targetClassId == 12
            assert self.failedCheckConfigFileEquality.targetClassCode == 0x120
            assert self.failedCheckConfigFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileEquality.targetFileName == sourceFile.fileName
            assert self.failedCheckConfigFileEquality.targetFileSize == sourceFile.fileSize
            assert self.failedCheckConfigFileEquality.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckConfigFileEquality.targetId == 55
            assert self.failedCheckConfigFileEquality.targetFileSize == sourceFile.fileSize

        self.failedCheckConfigFileEquality.lock()
        assert self.failedCheckConfigFileEquality.set_target_from_file(sourceFile) == False
        assert self.failedCheckConfigFileEquality.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckConfigFileEquality.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckConfigFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckConfigFileEquality.update({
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
        assert self.failedCheckConfigFileEquality.targetFilePath == "data/updated.toml"
        assert self.failedCheckConfigFileEquality.targetFileName == "updated.toml"
        assert self.failedCheckConfigFileEquality.targetFileSize == 88
        assert self.failedCheckConfigFileEquality.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckConfigFileEquality.targetId == 43
        assert self.failedCheckConfigFileEquality.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckConfigFileEquality(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="failed check config file equality_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileEquality_identity",
            description="instance of failed check config file equality error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileEquality_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check config file equality error_identity",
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
                FailedCheckConfigFileEquality.__init_from_dict__(instance.to_dict()),
                FailedCheckConfigFileEquality.__init_from_json__(instance.to_json()),
                FailedCheckConfigFileEquality.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckConfigFileEquality, FileEvent)
        assert isinstance(self.failedCheckConfigFileEquality, FileError)
        assert isinstance(self.failedCheckConfigFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckConfigFileEquality, FailedCheckFileEquality)
        assert isinstance(self.failedCheckConfigFileEquality, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileEquality, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileEquality, ConfigFileComparisonError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckConfigFileEquality.set_target_from_file, self.failedCheckConfigFileEquality.set_target_from_instance):
            self.failedCheckConfigFileEquality.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileEquality.targetConfigIsValid == True
            assert self.failedCheckConfigFileEquality.targetConfigFormat == "toml"
            assert self.failedCheckConfigFileEquality.targetConfigIsComplete == True

            checksum = self.failedCheckConfigFileEquality.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckConfigFileEquality.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckConfigFileEquality()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileEquality(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckConfigFileEquality, attrName, newValue)
            assert getattr(self.failedCheckConfigFileEquality, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckConfigFileEquality, attrName, badValue)

            assert getattr(self.failedCheckConfigFileEquality, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckConfigFileEquality, attrName)
            assert getattr(self.failedCheckConfigFileEquality, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckConfigFileEquality, f"_{attrName}", badValue)
            assert getattr(self.failedCheckConfigFileEquality, f"check_{attrName}_conformity")() == False
            assert self.failedCheckConfigFileEquality.check_attributes_conformity() == False
            assert self.failedCheckConfigFileEquality.to_dict() == {}
            assert str(self.failedCheckConfigFileEquality) == "class not conform"

            setattr(self.failedCheckConfigFileEquality, f"_{attrName}", goodValue)
            assert self.failedCheckConfigFileEquality.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckConfigFileEquality.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckConfigFileEquality.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckConfigFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckConfigFileEquality
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckConfigFileEquality.to_dict()
        checksum = self.failedCheckConfigFileEquality.checksum

        assert self.failedCheckConfigFileEquality.update("not_a_dict") == False
        assert self.failedCheckConfigFileEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckConfigFileEquality.from_dict("not_a_dict") == False
        assert self.failedCheckConfigFileEquality.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileEquality.checksum == checksum

        with mock.patch.object(FailedCheckFileEquality, "to_dict", return_value=False):
            assert self.failedCheckConfigFileEquality.to_dict() == {}
        with mock.patch.object(FailedCheckFileEquality, "from_dict", return_value=False):
            assert self.failedCheckConfigFileEquality.from_dict(data) == False
        with mock.patch.object(FailedCheckFileEquality, "check_attributes_conformity", return_value=False):
            assert self.failedCheckConfigFileEquality.check_attributes_conformity() == False

        self.failedCheckConfigFileEquality.lock()
        assert self.failedCheckConfigFileEquality.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileEquality.from_dict(data) == False