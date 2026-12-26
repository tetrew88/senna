"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileReadability import *

class Test_failedCheckConfigFileReadability_u(unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileReadability

            attribute:
                failedCheckConfigFileReadability: class to test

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
        self.failedCheckConfigFileReadability = FailedCheckConfigFileReadability(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="configFileInformationError",
            event="failed check config file readability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckConfigFileReadability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckConfigFileReadability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileReadabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckConfigFileReadability, FailedCheckConfigFileReadability)
        assert isinstance(self.failedCheckConfigFileReadability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileReadability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileReadability, ClassAccessError)
        assert isinstance(self.failedCheckConfigFileReadability, ClassAccessEvent)
        assert isinstance(self.failedCheckConfigFileReadability, ClassError)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileReadability, ClassEvent)
        assert isinstance(self.failedCheckConfigFileReadability, Error)
        assert isinstance(self.failedCheckConfigFileReadability, Event)
        assert isinstance(self.failedCheckConfigFileReadability, MainClass)
        assert isinstance(self.failedCheckConfigFileReadability, Exception)

        assert self.failedCheckConfigFileReadability.id == 1
        assert self.failedCheckConfigFileReadability.accessorName == "testAccessor"
        assert self.failedCheckConfigFileReadability.accessType == "check"
        assert self.failedCheckConfigFileReadability.targetId == 42
        assert self.failedCheckConfigFileReadability.eventType == "configFileInformationError"
        assert self.failedCheckConfigFileReadability.event == "failed check config file readability"
        assert self.failedCheckConfigFileReadability.eventCode == 500
        assert self.failedCheckConfigFileReadability.classType == "FailedCheckConfigFileReadability"
        assert self.failedCheckConfigFileReadability.className == "FailedCheckConfigFileReadability"
        assert self.failedCheckConfigFileReadability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckConfigFileReadability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed check config file readability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckConfigFileReadability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckConfigFileReadability):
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
            FailedCheckConfigFileReadability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckConfigFileReadability.to_dict()
        createdError = FailedCheckConfigFileReadability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileReadability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckConfigFileReadability.to_json()
        createdError = FailedCheckConfigFileReadability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileReadability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckConfigFileReadability.to_bytes()
        createdError = FailedCheckConfigFileReadability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileReadability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckConfigFileReadability.set_target_from_file, self.failedCheckConfigFileReadability.set_target_from_instance):
            self.failedCheckConfigFileReadability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileReadability.targetId == 55
            assert self.failedCheckConfigFileReadability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileReadability.targetClassName == "CustomFile"
            assert self.failedCheckConfigFileReadability.targetClassId == 12
            assert self.failedCheckConfigFileReadability.targetClassCode == 0x120
            assert self.failedCheckConfigFileReadability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileReadability.targetFileName == sourceFile.fileName
            assert self.failedCheckConfigFileReadability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckConfigFileReadability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckConfigFileReadability.targetId == 55
            assert self.failedCheckConfigFileReadability.targetFileSize == sourceFile.fileSize

        self.failedCheckConfigFileReadability.lock()
        assert self.failedCheckConfigFileReadability.set_target_from_file(sourceFile) == False
        assert self.failedCheckConfigFileReadability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckConfigFileReadability.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckConfigFileReadability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckConfigFileReadability.update({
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
        assert self.failedCheckConfigFileReadability.targetFilePath == "data/updated.toml"
        assert self.failedCheckConfigFileReadability.targetFileName == "updated.toml"
        assert self.failedCheckConfigFileReadability.targetFileSize == 88
        assert self.failedCheckConfigFileReadability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckConfigFileReadability.targetId == 43
        assert self.failedCheckConfigFileReadability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckConfigFileReadability(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check config file readability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileReadability_identity",
            description="instance of failed check config file readability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileReadability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check config file readability error_identity",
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
                FailedCheckConfigFileReadability.__init_from_dict__(instance.to_dict()),
                FailedCheckConfigFileReadability.__init_from_json__(instance.to_json()),
                FailedCheckConfigFileReadability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckConfigFileReadability, FileEvent)
        assert isinstance(self.failedCheckConfigFileReadability, FileError)
        assert isinstance(self.failedCheckConfigFileReadability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileReadability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileReadability, FailedCheckFileReadability)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileAccessError)
        assert isinstance(self.failedCheckConfigFileReadability, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckConfigFileReadability.set_target_from_file, self.failedCheckConfigFileReadability.set_target_from_instance):
            self.failedCheckConfigFileReadability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileReadability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileReadability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileReadability.targetConfigIsValid == True
            assert self.failedCheckConfigFileReadability.targetConfigFormat == "toml"
            assert self.failedCheckConfigFileReadability.targetConfigIsComplete == True

            checksum = self.failedCheckConfigFileReadability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckConfigFileReadability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckConfigFileReadability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileReadability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckConfigFileReadability, attrName, newValue)
            assert getattr(self.failedCheckConfigFileReadability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckConfigFileReadability, attrName, badValue)

            assert getattr(self.failedCheckConfigFileReadability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckConfigFileReadability, attrName)
            assert getattr(self.failedCheckConfigFileReadability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckConfigFileReadability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckConfigFileReadability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckConfigFileReadability.check_attributes_conformity() == False
            assert self.failedCheckConfigFileReadability.to_dict() == {}
            assert str(self.failedCheckConfigFileReadability) == "class not conform"

            setattr(self.failedCheckConfigFileReadability, f"_{attrName}", goodValue)
            assert self.failedCheckConfigFileReadability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckConfigFileReadability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckConfigFileReadability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckConfigFileReadability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckConfigFileReadability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckConfigFileReadability.to_dict()
        checksum = self.failedCheckConfigFileReadability.checksum

        assert self.failedCheckConfigFileReadability.update("not_a_dict") == False
        assert self.failedCheckConfigFileReadability.update({"unknownKey": 1}) == False
        assert self.failedCheckConfigFileReadability.from_dict("not_a_dict") == False
        assert self.failedCheckConfigFileReadability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileReadability.checksum == checksum

        with mock.patch.object(FailedCheckFileReadability, "to_dict", return_value=False):
            assert self.failedCheckConfigFileReadability.to_dict() == {}
        with mock.patch.object(FailedCheckFileReadability, "from_dict", return_value=False):
            assert self.failedCheckConfigFileReadability.from_dict(data) == False
        with mock.patch.object(FailedCheckFileReadability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckConfigFileReadability.check_attributes_conformity() == False

        self.failedCheckConfigFileReadability.lock()
        assert self.failedCheckConfigFileReadability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileReadability.from_dict(data) == False