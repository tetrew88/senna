"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.incompatibleConfigFileComparison import *

class Test_incompatibleConfigFileComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleConfigFileComparison

            attribute:
                incompatibleConfigFileComparison: class to test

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
        self.incompatibleConfigFileComparison = IncompatibleConfigFileComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetFile",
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
            event="incompatible config file comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleConfigFileComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleConfigFileComparison",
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
        assert isinstance(self.incompatibleConfigFileComparison, IncompatibleConfigFileComparison)
        assert isinstance(self.incompatibleConfigFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleConfigFileComparison, ClassComparisonError)
        assert isinstance(self.incompatibleConfigFileComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleConfigFileComparison, ClassError)
        assert isinstance(self.incompatibleConfigFileComparison, ConfigFileError)
        assert isinstance(self.incompatibleConfigFileComparison, ConfigFileEvent)
        assert isinstance(self.incompatibleConfigFileComparison, ClassEvent)
        assert isinstance(self.incompatibleConfigFileComparison, Error)
        assert isinstance(self.incompatibleConfigFileComparison, Event)
        assert isinstance(self.incompatibleConfigFileComparison, MainClass)
        assert isinstance(self.incompatibleConfigFileComparison, Exception)

        assert self.incompatibleConfigFileComparison.id == 1
        assert self.incompatibleConfigFileComparison.comparedId == 99
        assert self.incompatibleConfigFileComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleConfigFileComparison.targetId == 42
        assert self.incompatibleConfigFileComparison.eventType == "configFileComparisonError"
        assert self.incompatibleConfigFileComparison.event == "incompatible config file comparison"
        assert self.incompatibleConfigFileComparison.eventCode == 422
        assert self.incompatibleConfigFileComparison.classType == "IncompatibleConfigFileComparison"
        assert self.incompatibleConfigFileComparison.className == "IncompatibleConfigFileComparison"
        assert self.incompatibleConfigFileComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleConfigFileComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileComparisonError"
        assert defaultErr.event == "incompatible config file comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleConfigFileComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleConfigFileComparison):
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
            IncompatibleConfigFileComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleConfigFileComparison.to_dict()
        createdError = IncompatibleConfigFileComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleConfigFileComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleConfigFileComparison.to_json()
        createdError = IncompatibleConfigFileComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleConfigFileComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleConfigFileComparison.to_bytes()
        createdError = IncompatibleConfigFileComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleConfigFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "configFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleConfigFileComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.incompatibleConfigFileComparison.set_target_from_file, self.incompatibleConfigFileComparison.set_target_from_instance):
            self.incompatibleConfigFileComparison.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.incompatibleConfigFileComparison.targetId == 55
            assert self.incompatibleConfigFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleConfigFileComparison.targetClassName == "CustomFile"
            assert self.incompatibleConfigFileComparison.targetClassId == 12
            assert self.incompatibleConfigFileComparison.targetClassCode == 0x120
            assert self.incompatibleConfigFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleConfigFileComparison.targetFileName == sourceFile.fileName
            assert self.incompatibleConfigFileComparison.targetFileSize == sourceFile.fileSize
            assert self.incompatibleConfigFileComparison.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.incompatibleConfigFileComparison.targetId == 55
            assert self.incompatibleConfigFileComparison.targetFileSize == sourceFile.fileSize

        self.incompatibleConfigFileComparison.lock()
        assert self.incompatibleConfigFileComparison.set_target_from_file(sourceFile) == False
        assert self.incompatibleConfigFileComparison.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.incompatibleConfigFileComparison.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = IncompatibleConfigFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.incompatibleConfigFileComparison.update({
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
        assert self.incompatibleConfigFileComparison.targetFilePath == "data/updated.toml"
        assert self.incompatibleConfigFileComparison.targetFileName == "updated.toml"
        assert self.incompatibleConfigFileComparison.targetFileSize == 88
        assert self.incompatibleConfigFileComparison.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.incompatibleConfigFileComparison.targetId == 43
        assert self.incompatibleConfigFileComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleConfigFileComparison(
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
            event="incompatible config file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible config file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible config file comparison error_identity",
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
                IncompatibleConfigFileComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleConfigFileComparison.__init_from_json__(instance.to_json()),
                IncompatibleConfigFileComparison.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.incompatibleConfigFileComparison, FileEvent)
        assert isinstance(self.incompatibleConfigFileComparison, FileError)
        assert isinstance(self.incompatibleConfigFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleConfigFileComparison, IncompatibleFileComparison)
        assert isinstance(self.incompatibleConfigFileComparison, ConfigFileEvent)
        assert isinstance(self.incompatibleConfigFileComparison, ConfigFileError)
        assert isinstance(self.incompatibleConfigFileComparison, ConfigFileComparisonError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.incompatibleConfigFileComparison.set_target_from_file, self.incompatibleConfigFileComparison.set_target_from_instance):
            self.incompatibleConfigFileComparison.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.incompatibleConfigFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleConfigFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleConfigFileComparison.targetConfigIsValid == True
            assert self.incompatibleConfigFileComparison.targetConfigFormat == "toml"
            assert self.incompatibleConfigFileComparison.targetConfigIsComplete == True

            checksum = self.incompatibleConfigFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleConfigFileComparison.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = IncompatibleConfigFileComparison()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            IncompatibleConfigFileComparison(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.incompatibleConfigFileComparison, attrName, newValue)
            assert getattr(self.incompatibleConfigFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleConfigFileComparison, attrName, badValue)

            assert getattr(self.incompatibleConfigFileComparison, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.incompatibleConfigFileComparison, attrName)
            assert getattr(self.incompatibleConfigFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleConfigFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleConfigFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleConfigFileComparison.check_attributes_conformity() == False
            assert self.incompatibleConfigFileComparison.to_dict() == {}
            assert str(self.incompatibleConfigFileComparison) == "class not conform"

            setattr(self.incompatibleConfigFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleConfigFileComparison.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.incompatibleConfigFileComparison.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.incompatibleConfigFileComparison.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = IncompatibleConfigFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleConfigFileComparison
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.incompatibleConfigFileComparison.to_dict()
        checksum = self.incompatibleConfigFileComparison.checksum

        assert self.incompatibleConfigFileComparison.update("not_a_dict") == False
        assert self.incompatibleConfigFileComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleConfigFileComparison.from_dict("not_a_dict") == False
        assert self.incompatibleConfigFileComparison.from_dict({"targetConfigIsValid": False}) == False
        assert self.incompatibleConfigFileComparison.checksum == checksum

        with mock.patch.object(IncompatibleFileComparison, "to_dict", return_value=False):
            assert self.incompatibleConfigFileComparison.to_dict() == {}
        with mock.patch.object(IncompatibleFileComparison, "from_dict", return_value=False):
            assert self.incompatibleConfigFileComparison.from_dict(data) == False
        with mock.patch.object(IncompatibleFileComparison, "check_attributes_conformity", return_value=False):
            assert self.incompatibleConfigFileComparison.check_attributes_conformity() == False

        self.incompatibleConfigFileComparison.lock()
        assert self.incompatibleConfigFileComparison.update({"targetConfigIsValid": False}) == False
        assert self.incompatibleConfigFileComparison.from_dict(data) == False