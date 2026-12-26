"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedCheckConfigFileChecksum import *

class Test_failedCheckConfigFileChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileChecksum

            attribute:
                failedCheckConfigFileChecksum: class to test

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
        self.failedCheckConfigFileChecksum = FailedCheckConfigFileChecksum(
            id=1,
            accessorName="testVerifier",
            accessType="verify",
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
            eventType="configFileAccessError",
            event="failed check config file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckConfigFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckConfigFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckConfigFileChecksum, FailedCheckConfigFileChecksum)
        assert isinstance(self.failedCheckConfigFileChecksum, FileAccessError)
        assert isinstance(self.failedCheckConfigFileChecksum, ClassAccessError)
        assert isinstance(self.failedCheckConfigFileChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckConfigFileChecksum, ClassError)
        assert isinstance(self.failedCheckConfigFileChecksum, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileChecksum, ClassEvent)
        assert isinstance(self.failedCheckConfigFileChecksum, Error)
        assert isinstance(self.failedCheckConfigFileChecksum, Event)
        assert isinstance(self.failedCheckConfigFileChecksum, MainClass)
        assert isinstance(self.failedCheckConfigFileChecksum, Exception)

        assert self.failedCheckConfigFileChecksum.id == 1
        assert self.failedCheckConfigFileChecksum.accessorName == "testVerifier"
        assert self.failedCheckConfigFileChecksum.accessType == "verify"
        assert self.failedCheckConfigFileChecksum.targetId == 42
        assert self.failedCheckConfigFileChecksum.eventType == "configFileAccessError"
        assert self.failedCheckConfigFileChecksum.event == "failed check config file checksum"
        assert self.failedCheckConfigFileChecksum.eventCode == 500
        assert self.failedCheckConfigFileChecksum.classType == "FailedCheckConfigFileChecksum"
        assert self.failedCheckConfigFileChecksum.className == "FailedCheckConfigFileChecksum"
        assert self.failedCheckConfigFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckConfigFileChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileAccessError"
        assert defaultErr.event == "failed check config file checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckConfigFileChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckConfigFileChecksum):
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
            FailedCheckConfigFileChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckConfigFileChecksum.to_dict()
        createdError = FailedCheckConfigFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testVerifier"
        assert createdError.accessType == "verify"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileChecksum.__init_from_dict__({"accessorName": "testVerifier"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckConfigFileChecksum.to_json()
        createdError = FailedCheckConfigFileChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileChecksum.__init_from_json__(json.dumps({"accessorName": "testVerifier"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckConfigFileChecksum.to_bytes()
        createdError = FailedCheckConfigFileChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckConfigFileChecksum.__init_from_bytes__(json.dumps({"accessorName": "testVerifier"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckConfigFileChecksum.set_target_from_file, self.failedCheckConfigFileChecksum.set_target_from_instance):
            self.failedCheckConfigFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileChecksum.targetId == 55
            assert self.failedCheckConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileChecksum.targetClassName == "CustomFile"
            assert self.failedCheckConfigFileChecksum.targetClassId == 12
            assert self.failedCheckConfigFileChecksum.targetClassCode == 0x120
            assert self.failedCheckConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileChecksum.targetFileName == sourceFile.fileName
            assert self.failedCheckConfigFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.failedCheckConfigFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckConfigFileChecksum.targetId == 55
            assert self.failedCheckConfigFileChecksum.targetFileSize == sourceFile.fileSize

        self.failedCheckConfigFileChecksum.lock()
        assert self.failedCheckConfigFileChecksum.set_target_from_file(sourceFile) == False
        assert self.failedCheckConfigFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckConfigFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckConfigFileChecksum.update({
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
        assert self.failedCheckConfigFileChecksum.targetFilePath == "data/updated.toml"
        assert self.failedCheckConfigFileChecksum.targetFileName == "updated.toml"
        assert self.failedCheckConfigFileChecksum.targetFileSize == 88
        assert self.failedCheckConfigFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckConfigFileChecksum.targetId == 43
        assert self.failedCheckConfigFileChecksum.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckConfigFileChecksum(
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessError_identity",
            event="failed check config file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileChecksum_identity",
            description="instance of failed check config file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check config file checksum error_identity",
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
                FailedCheckConfigFileChecksum.__init_from_dict__(instance.to_dict()),
                FailedCheckConfigFileChecksum.__init_from_json__(instance.to_json()),
                FailedCheckConfigFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckConfigFileChecksum, FileEvent)
        assert isinstance(self.failedCheckConfigFileChecksum, FileError)
        assert isinstance(self.failedCheckConfigFileChecksum, FileAccessError)
        assert isinstance(self.failedCheckConfigFileChecksum, FailedCheckFileChecksum)
        assert isinstance(self.failedCheckConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.failedCheckConfigFileChecksum, ConfigFileError)
        assert isinstance(self.failedCheckConfigFileChecksum, ConfigFileAccessError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckConfigFileChecksum.set_target_from_file, self.failedCheckConfigFileChecksum.set_target_from_instance):
            self.failedCheckConfigFileChecksum.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedCheckConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedCheckConfigFileChecksum.targetConfigIsValid == True
            assert self.failedCheckConfigFileChecksum.targetConfigFormat == "toml"
            assert self.failedCheckConfigFileChecksum.targetConfigIsComplete == True

            checksum = self.failedCheckConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckConfigFileChecksum.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckConfigFileChecksum()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckConfigFileChecksum(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckConfigFileChecksum, attrName, newValue)
            assert getattr(self.failedCheckConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckConfigFileChecksum, attrName, badValue)

            assert getattr(self.failedCheckConfigFileChecksum, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckConfigFileChecksum, attrName)
            assert getattr(self.failedCheckConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedCheckConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedCheckConfigFileChecksum.check_attributes_conformity() == False
            assert self.failedCheckConfigFileChecksum.to_dict() == {}
            assert str(self.failedCheckConfigFileChecksum) == "class not conform"

            setattr(self.failedCheckConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.failedCheckConfigFileChecksum.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckConfigFileChecksum.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckConfigFileChecksum.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckConfigFileChecksum
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckConfigFileChecksum.to_dict()
        checksum = self.failedCheckConfigFileChecksum.checksum

        assert self.failedCheckConfigFileChecksum.update("not_a_dict") == False
        assert self.failedCheckConfigFileChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckConfigFileChecksum.from_dict("not_a_dict") == False
        assert self.failedCheckConfigFileChecksum.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileChecksum.checksum == checksum

        with mock.patch.object(FailedCheckFileChecksum, "to_dict", return_value=False):
            assert self.failedCheckConfigFileChecksum.to_dict() == {}
        with mock.patch.object(FailedCheckFileChecksum, "from_dict", return_value=False):
            assert self.failedCheckConfigFileChecksum.from_dict(data) == False
        with mock.patch.object(FailedCheckFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.failedCheckConfigFileChecksum.check_attributes_conformity() == False

        self.failedCheckConfigFileChecksum.lock()
        assert self.failedCheckConfigFileChecksum.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckConfigFileChecksum.from_dict(data) == False