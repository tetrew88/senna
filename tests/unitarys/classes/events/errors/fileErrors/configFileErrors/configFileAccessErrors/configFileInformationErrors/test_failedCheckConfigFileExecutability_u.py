"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExecutability import *

class Test_failedCheckConfigFileExecutability_u(unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileExecutability

            attribute:
                failedCheckConfigFileExecutability: class to test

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
        self.failedCheckConfigFileExecutability = FailedCheckConfigFileExecutability(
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
            event="failed check config file executability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckConfigFileExecutability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckConfigFileExecutability",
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
        assert isinstance(self.failedCheckConfigFileExecutability, FailedCheckConfigFileExecutability)
        assert isinstance(self.failedCheckConfigFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileExecutability, ClassAccessError)
        assert isinstance(self.failedCheckConfigFileExecutability, ClassAccessEvent)
        assert isinstance(self.failedCheckConfigFileExecutability, ClassError)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileExecutability, ClassEvent)
        assert isinstance(self.failedCheckConfigFileExecutability, Error)
        assert isinstance(self.failedCheckConfigFileExecutability, Event)
        assert isinstance(self.failedCheckConfigFileExecutability, MainClass)
        assert isinstance(self.failedCheckConfigFileExecutability, Exception)

        assert self.failedCheckConfigFileExecutability.id == 1
        assert self.failedCheckConfigFileExecutability.accessorName == "testAccessor"
        assert self.failedCheckConfigFileExecutability.accessType == "check"
        assert self.failedCheckConfigFileExecutability.targetId == 42
        assert self.failedCheckConfigFileExecutability.eventType == "configFileInformationError"
        assert self.failedCheckConfigFileExecutability.event == "failed check config file executability"
        assert self.failedCheckConfigFileExecutability.eventCode == 500
        assert self.failedCheckConfigFileExecutability.classType == "FailedCheckConfigFileExecutability"
        assert self.failedCheckConfigFileExecutability.className == "FailedCheckConfigFileExecutability"
        assert self.failedCheckConfigFileExecutability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckConfigFileExecutability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed check config file executability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckConfigFileExecutability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckConfigFileExecutability):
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
            FailedCheckConfigFileExecutability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckConfigFileExecutability.to_dict()
        createdError = FailedCheckConfigFileExecutability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckConfigFileExecutability)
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
            FailedCheckConfigFileExecutability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileExecutability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckConfigFileExecutability.to_json()
        createdError = FailedCheckConfigFileExecutability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckConfigFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileExecutability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckConfigFileExecutability.to_bytes()
        createdError = FailedCheckConfigFileExecutability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckConfigFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileExecutability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckConfigFileExecutability.set_target_from_file, self.failedCheckConfigFileExecutability.set_target_from_instance):
            self.failedCheckConfigFileExecutability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileExecutability.targetId == 55
            assert self.failedCheckConfigFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileExecutability.targetClassName == "CustomFile"
            assert self.failedCheckConfigFileExecutability.targetClassId == 12
            assert self.failedCheckConfigFileExecutability.targetClassCode == 0x120
            assert self.failedCheckConfigFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileExecutability.targetFileName == sourceFile.fileName
            assert self.failedCheckConfigFileExecutability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckConfigFileExecutability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckConfigFileExecutability.targetId == 55
            assert self.failedCheckConfigFileExecutability.targetFileSize == sourceFile.fileSize

        self.failedCheckConfigFileExecutability.lock()
        assert self.failedCheckConfigFileExecutability.set_target_from_file(sourceFile) == False
        assert self.failedCheckConfigFileExecutability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckConfigFileExecutability.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckConfigFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckConfigFileExecutability.update({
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
        assert self.failedCheckConfigFileExecutability.targetFilePath == "data/updated.toml"
        assert self.failedCheckConfigFileExecutability.targetFileName == "updated.toml"
        assert self.failedCheckConfigFileExecutability.targetFileSize == 88
        assert self.failedCheckConfigFileExecutability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckConfigFileExecutability.targetId == 43
        assert self.failedCheckConfigFileExecutability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckConfigFileExecutability(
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
            event="failed check config file executability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExecutability_identity",
            description="instance of failed check config file executability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExecutability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check config file executability error_identity",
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
                FailedCheckConfigFileExecutability.__init_from_dict__(instance.to_dict()),
                FailedCheckConfigFileExecutability.__init_from_json__(instance.to_json()),
                FailedCheckConfigFileExecutability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckConfigFileExecutability, FileEvent)
        assert isinstance(self.failedCheckConfigFileExecutability, FileError)
        assert isinstance(self.failedCheckConfigFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileExecutability, FailedCheckFileExecutability)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileAccessError)
        assert isinstance(self.failedCheckConfigFileExecutability, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckConfigFileExecutability.set_target_from_file, self.failedCheckConfigFileExecutability.set_target_from_instance):
            self.failedCheckConfigFileExecutability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileExecutability.targetConfigIsValid == True
            assert self.failedCheckConfigFileExecutability.targetConfigFormat == "toml"
            assert self.failedCheckConfigFileExecutability.targetConfigIsComplete == True

            checksum = self.failedCheckConfigFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckConfigFileExecutability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckConfigFileExecutability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileExecutability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckConfigFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckConfigFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckConfigFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckConfigFileExecutability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckConfigFileExecutability, attrName)
            assert getattr(self.failedCheckConfigFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckConfigFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckConfigFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckConfigFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckConfigFileExecutability.to_dict() == {}
            assert str(self.failedCheckConfigFileExecutability) == "class not conform"

            setattr(self.failedCheckConfigFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckConfigFileExecutability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckConfigFileExecutability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckConfigFileExecutability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckConfigFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckConfigFileExecutability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckConfigFileExecutability.to_dict()
        checksum = self.failedCheckConfigFileExecutability.checksum

        assert self.failedCheckConfigFileExecutability.update("not_a_dict") == False
        assert self.failedCheckConfigFileExecutability.update({"unknownKey": 1}) == False
        assert self.failedCheckConfigFileExecutability.from_dict("not_a_dict") == False
        assert self.failedCheckConfigFileExecutability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileExecutability.checksum == checksum

        with mock.patch.object(FailedCheckFileExecutability, "to_dict", return_value=False):
            assert self.failedCheckConfigFileExecutability.to_dict() == {}
        with mock.patch.object(FailedCheckFileExecutability, "from_dict", return_value=False):
            assert self.failedCheckConfigFileExecutability.from_dict(data) == False
        with mock.patch.object(FailedCheckFileExecutability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckConfigFileExecutability.check_attributes_conformity() == False

        self.failedCheckConfigFileExecutability.lock()
        assert self.failedCheckConfigFileExecutability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileExecutability.from_dict(data) == False