"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFileChecksum import *

class Test_invalidConfigFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidConfigFileChecksum

            attribute:
                invalidConfigFileChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
                        check_attributes_conformity
                    verify methods:
                        verify_instance_checksum
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.invalidConfigFileChecksum = InvalidConfigFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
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
            event="invalid config file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidConfigFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidConfigFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidConfigFileChecksum, InvalidConfigFileChecksum)
        assert isinstance(self.invalidConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidConfigFileChecksum, ClassAccessError)
        assert isinstance(self.invalidConfigFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidConfigFileChecksum, ClassError)
        assert isinstance(self.invalidConfigFileChecksum, ConfigFileError)
        assert isinstance(self.invalidConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.invalidConfigFileChecksum, ClassEvent)
        assert isinstance(self.invalidConfigFileChecksum, Error)
        assert isinstance(self.invalidConfigFileChecksum, Event)
        assert isinstance(self.invalidConfigFileChecksum, MainClass)
        assert isinstance(self.invalidConfigFileChecksum, Exception)

        assert self.invalidConfigFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidConfigFileChecksum.actualChecksum == "b" * 64
        assert self.invalidConfigFileChecksum.accessType == "verify"
        assert self.invalidConfigFileChecksum.eventType == "configFileAccessError"
        assert self.invalidConfigFileChecksum.eventCode == 422
        assert self.invalidConfigFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidConfigFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "configFileAccessError"
        assert defaultErr.event == "invalid config file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidConfigFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidConfigFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidConfigFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidConfigFileChecksum.expectedChecksum = 123

        self.invalidConfigFileChecksum.actualChecksum = "d" * 64
        assert self.invalidConfigFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidConfigFileChecksum.actualChecksum = 123

        self.invalidConfigFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidConfigFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidConfigFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidConfigFileChecksum.to_dict()
        createdError = InvalidConfigFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidConfigFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidConfigFileChecksum.__init_from_json__(self.invalidConfigFileChecksum.to_json())
        assert isinstance(createdError, InvalidConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidConfigFileChecksum.__init_from_bytes__(self.invalidConfigFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidConfigFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidConfigFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidConfigFileChecksum.check_attributes_conformity() == True

        target = ConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidConfigFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidConfigFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidConfigFileChecksum.targetId == 99
        assert self.invalidConfigFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidConfigFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidConfigFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidConfigFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidConfigFileChecksum.actualChecksum == "2" * 64

        assert self.invalidConfigFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidConfigFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidConfigFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidConfigFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidConfigFileChecksum)
        self.invalidConfigFileChecksum._expectedChecksum = 123
        assert str(self.invalidConfigFileChecksum) == "class not conform"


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

        for setTarget in (self.invalidConfigFileChecksum.set_target_from_file, self.invalidConfigFileChecksum.set_target_from_instance):
            self.invalidConfigFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidConfigFileChecksum.targetId == 55
            assert self.invalidConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidConfigFileChecksum.targetClassName == "CustomFile"
            assert self.invalidConfigFileChecksum.targetClassId == 12
            assert self.invalidConfigFileChecksum.targetClassCode == 0x120
            assert self.invalidConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidConfigFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidConfigFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidConfigFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidConfigFileChecksum.targetId == 55
            assert self.invalidConfigFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidConfigFileChecksum.lock()
        assert self.invalidConfigFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidConfigFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidConfigFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidConfigFileChecksum.update({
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
        assert self.invalidConfigFileChecksum.targetFilePath == "data/updated.toml"
        assert self.invalidConfigFileChecksum.targetFileName == "updated.toml"
        assert self.invalidConfigFileChecksum.targetFileSize == 88
        assert self.invalidConfigFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidConfigFileChecksum.targetId == 43
        assert self.invalidConfigFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidConfigFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidConfigFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidConfigFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidConfigFileChecksum.check_attributes_conformity() == False
                assert self.invalidConfigFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidConfigFileChecksum.to_dict()
        checksum = self.invalidConfigFileChecksum.checksum

        assert self.invalidConfigFileChecksum.update(False) == False
        assert self.invalidConfigFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidConfigFileChecksum.from_dict(False) == False

        with patch.object(InvalidFileChecksum, 'from_dict', return_value=False):
            assert self.invalidConfigFileChecksum.from_dict(data) == False

        with patch.object(InvalidFileChecksum, 'to_dict', return_value=False):
            assert self.invalidConfigFileChecksum.to_dict() == {}

        assert self.invalidConfigFileChecksum.checksum == checksum

        self.invalidConfigFileChecksum.lock()
        checksum = self.invalidConfigFileChecksum.checksum
        assert self.invalidConfigFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidConfigFileChecksum.from_dict(data) == False
        assert self.invalidConfigFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = ConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidConfigFileChecksum.checksum

        assert self.invalidConfigFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidConfigFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidConfigFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidConfigFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidConfigFileChecksum.checksum == checksum

        self.invalidConfigFileChecksum.lock()
        assert self.invalidConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidConfigFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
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
            event="invalid config file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid config file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid config file checksum error_identity",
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
                InvalidConfigFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidConfigFileChecksum.__init_from_json__(instance.to_json()),
                InvalidConfigFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidConfigFileChecksum, FileEvent)
        assert isinstance(self.invalidConfigFileChecksum, FileError)
        assert isinstance(self.invalidConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidConfigFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.invalidConfigFileChecksum, ConfigFileError)
        assert isinstance(self.invalidConfigFileChecksum, ConfigFileAccessError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidConfigFileChecksum.set_target_from_file, self.invalidConfigFileChecksum.set_target_from_instance):
            self.invalidConfigFileChecksum.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidConfigFileChecksum.targetConfigIsValid == True
            assert self.invalidConfigFileChecksum.targetConfigFormat == "toml"
            assert self.invalidConfigFileChecksum.targetConfigIsComplete == True

            checksum = self.invalidConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidConfigFileChecksum.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidConfigFileChecksum()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidConfigFileChecksum(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidConfigFileChecksum, attrName, newValue)
            assert getattr(self.invalidConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidConfigFileChecksum, attrName, badValue)

            assert getattr(self.invalidConfigFileChecksum, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidConfigFileChecksum, attrName)
            assert getattr(self.invalidConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidConfigFileChecksum.check_attributes_conformity() == False
            assert self.invalidConfigFileChecksum.to_dict() == {}
            assert str(self.invalidConfigFileChecksum) == "class not conform"

            setattr(self.invalidConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidConfigFileChecksum.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidConfigFileChecksum.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidConfigFileChecksum.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidConfigFileChecksum
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.invalidConfigFileChecksum.to_dict()
        checksum = self.invalidConfigFileChecksum.checksum

        assert self.invalidConfigFileChecksum.update("not_a_dict") == False
        assert self.invalidConfigFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidConfigFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidConfigFileChecksum.from_dict({"targetConfigIsValid": False}) == False
        assert self.invalidConfigFileChecksum.checksum == checksum

        with mock.patch.object(InvalidFileChecksum, "to_dict", return_value=False):
            assert self.invalidConfigFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidFileChecksum, "from_dict", return_value=False):
            assert self.invalidConfigFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidConfigFileChecksum.check_attributes_conformity() == False

        self.invalidConfigFileChecksum.lock()
        assert self.invalidConfigFileChecksum.update({"targetConfigIsValid": False}) == False
        assert self.invalidConfigFileChecksum.from_dict(data) == False