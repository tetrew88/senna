"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileWritability import *

class Test_failedCheckConfigFileWritability_u(unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileWritability

            attribute:
                failedCheckConfigFileWritability: class to test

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
        self.failedCheckConfigFileWritability = FailedCheckConfigFileWritability(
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
            event="failed check config file writability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckConfigFileWritability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckConfigFileWritability",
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
        assert isinstance(self.failedCheckConfigFileWritability, FailedCheckConfigFileWritability)
        assert isinstance(self.failedCheckConfigFileWritability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileWritability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileWritability, ClassAccessError)
        assert isinstance(self.failedCheckConfigFileWritability, ClassAccessEvent)
        assert isinstance(self.failedCheckConfigFileWritability, ClassError)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileWritability, ClassEvent)
        assert isinstance(self.failedCheckConfigFileWritability, Error)
        assert isinstance(self.failedCheckConfigFileWritability, Event)
        assert isinstance(self.failedCheckConfigFileWritability, MainClass)
        assert isinstance(self.failedCheckConfigFileWritability, Exception)

        assert self.failedCheckConfigFileWritability.id == 1
        assert self.failedCheckConfigFileWritability.accessorName == "testAccessor"
        assert self.failedCheckConfigFileWritability.accessType == "check"
        assert self.failedCheckConfigFileWritability.targetId == 42
        assert self.failedCheckConfigFileWritability.eventType == "configFileInformationError"
        assert self.failedCheckConfigFileWritability.event == "failed check config file writability"
        assert self.failedCheckConfigFileWritability.eventCode == 500
        assert self.failedCheckConfigFileWritability.classType == "FailedCheckConfigFileWritability"
        assert self.failedCheckConfigFileWritability.className == "FailedCheckConfigFileWritability"
        assert self.failedCheckConfigFileWritability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckConfigFileWritability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed check config file writability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckConfigFileWritability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckConfigFileWritability):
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
            FailedCheckConfigFileWritability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckConfigFileWritability.to_dict()
        createdError = FailedCheckConfigFileWritability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckConfigFileWritability)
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
            FailedCheckConfigFileWritability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileWritability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckConfigFileWritability.to_json()
        createdError = FailedCheckConfigFileWritability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckConfigFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileWritability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckConfigFileWritability.to_bytes()
        createdError = FailedCheckConfigFileWritability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckConfigFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileWritability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckConfigFileWritability.set_target_from_file, self.failedCheckConfigFileWritability.set_target_from_instance):
            self.failedCheckConfigFileWritability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileWritability.targetId == 55
            assert self.failedCheckConfigFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileWritability.targetClassName == "CustomFile"
            assert self.failedCheckConfigFileWritability.targetClassId == 12
            assert self.failedCheckConfigFileWritability.targetClassCode == 0x120
            assert self.failedCheckConfigFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileWritability.targetFileName == sourceFile.fileName
            assert self.failedCheckConfigFileWritability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckConfigFileWritability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckConfigFileWritability.targetId == 55
            assert self.failedCheckConfigFileWritability.targetFileSize == sourceFile.fileSize

        self.failedCheckConfigFileWritability.lock()
        assert self.failedCheckConfigFileWritability.set_target_from_file(sourceFile) == False
        assert self.failedCheckConfigFileWritability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckConfigFileWritability.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckConfigFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckConfigFileWritability.update({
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
        assert self.failedCheckConfigFileWritability.targetFilePath == "data/updated.toml"
        assert self.failedCheckConfigFileWritability.targetFileName == "updated.toml"
        assert self.failedCheckConfigFileWritability.targetFileSize == 88
        assert self.failedCheckConfigFileWritability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckConfigFileWritability.targetId == 43
        assert self.failedCheckConfigFileWritability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckConfigFileWritability(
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
            event="failed check config file writability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileWritability_identity",
            description="instance of failed check config file writability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileWritability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check config file writability error_identity",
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
                FailedCheckConfigFileWritability.__init_from_dict__(instance.to_dict()),
                FailedCheckConfigFileWritability.__init_from_json__(instance.to_json()),
                FailedCheckConfigFileWritability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckConfigFileWritability, FileEvent)
        assert isinstance(self.failedCheckConfigFileWritability, FileError)
        assert isinstance(self.failedCheckConfigFileWritability, FileAccessError)
        assert isinstance(self.failedCheckConfigFileWritability, FileInformationError)
        assert isinstance(self.failedCheckConfigFileWritability, FailedCheckFileWritability)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileAccessError)
        assert isinstance(self.failedCheckConfigFileWritability, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckConfigFileWritability.set_target_from_file, self.failedCheckConfigFileWritability.set_target_from_instance):
            self.failedCheckConfigFileWritability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileWritability.targetConfigIsValid == True
            assert self.failedCheckConfigFileWritability.targetConfigFormat == "toml"
            assert self.failedCheckConfigFileWritability.targetConfigIsComplete == True

            checksum = self.failedCheckConfigFileWritability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckConfigFileWritability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckConfigFileWritability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileWritability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckConfigFileWritability, attrName, newValue)
            assert getattr(self.failedCheckConfigFileWritability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckConfigFileWritability, attrName, badValue)

            assert getattr(self.failedCheckConfigFileWritability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckConfigFileWritability, attrName)
            assert getattr(self.failedCheckConfigFileWritability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckConfigFileWritability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckConfigFileWritability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckConfigFileWritability.check_attributes_conformity() == False
            assert self.failedCheckConfigFileWritability.to_dict() == {}
            assert str(self.failedCheckConfigFileWritability) == "class not conform"

            setattr(self.failedCheckConfigFileWritability, f"_{attrName}", goodValue)
            assert self.failedCheckConfigFileWritability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckConfigFileWritability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckConfigFileWritability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckConfigFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckConfigFileWritability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckConfigFileWritability.to_dict()
        checksum = self.failedCheckConfigFileWritability.checksum

        assert self.failedCheckConfigFileWritability.update("not_a_dict") == False
        assert self.failedCheckConfigFileWritability.update({"unknownKey": 1}) == False
        assert self.failedCheckConfigFileWritability.from_dict("not_a_dict") == False
        assert self.failedCheckConfigFileWritability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileWritability.checksum == checksum

        with mock.patch.object(FailedCheckFileWritability, "to_dict", return_value=False):
            assert self.failedCheckConfigFileWritability.to_dict() == {}
        with mock.patch.object(FailedCheckFileWritability, "from_dict", return_value=False):
            assert self.failedCheckConfigFileWritability.from_dict(data) == False
        with mock.patch.object(FailedCheckFileWritability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckConfigFileWritability.check_attributes_conformity() == False

        self.failedCheckConfigFileWritability.lock()
        assert self.failedCheckConfigFileWritability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileWritability.from_dict(data) == False