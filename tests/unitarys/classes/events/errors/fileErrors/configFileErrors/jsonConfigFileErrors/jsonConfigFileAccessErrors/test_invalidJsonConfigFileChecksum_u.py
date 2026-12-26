"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileChecksum import *

class Test_invalidJsonConfigFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFileChecksum

            attribute:
                invalidJsonConfigFileChecksum: class to test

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
        self.invalidJsonConfigFileChecksum = InvalidJsonConfigFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="jsonConfigFileAccessError",
            event="invalid json config file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidJsonConfigFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonConfigFileChecksum",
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
        assert isinstance(self.invalidJsonConfigFileChecksum, InvalidJsonConfigFileChecksum)
        assert isinstance(self.invalidJsonConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonConfigFileChecksum, ClassAccessError)
        assert isinstance(self.invalidJsonConfigFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, ClassError)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonConfigFileError)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, ClassEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, Error)
        assert isinstance(self.invalidJsonConfigFileChecksum, Event)
        assert isinstance(self.invalidJsonConfigFileChecksum, MainClass)
        assert isinstance(self.invalidJsonConfigFileChecksum, Exception)

        assert self.invalidJsonConfigFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidJsonConfigFileChecksum.actualChecksum == "b" * 64
        assert self.invalidJsonConfigFileChecksum.accessType == "verify"
        assert self.invalidJsonConfigFileChecksum.eventType == "jsonConfigFileAccessError"
        assert self.invalidJsonConfigFileChecksum.eventCode == 422
        assert self.invalidJsonConfigFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonConfigFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "jsonConfigFileAccessError"
        assert defaultErr.event == "invalid json config file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonConfigFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidJsonConfigFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidJsonConfigFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonConfigFileChecksum.expectedChecksum = 123

        self.invalidJsonConfigFileChecksum.actualChecksum = "d" * 64
        assert self.invalidJsonConfigFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonConfigFileChecksum.actualChecksum = 123

        self.invalidJsonConfigFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidJsonConfigFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidJsonConfigFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonConfigFileChecksum.to_dict()
        createdError = InvalidJsonConfigFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonConfigFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidJsonConfigFileChecksum.__init_from_json__(self.invalidJsonConfigFileChecksum.to_json())
        assert isinstance(createdError, InvalidJsonConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidJsonConfigFileChecksum.__init_from_bytes__(self.invalidJsonConfigFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidJsonConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidJsonConfigFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidJsonConfigFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == True

        target = JsonConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidJsonConfigFileChecksum.targetId == 99
        assert self.invalidJsonConfigFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidJsonConfigFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidJsonConfigFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidJsonConfigFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidJsonConfigFileChecksum.actualChecksum == "2" * 64

        assert self.invalidJsonConfigFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidJsonConfigFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidJsonConfigFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidJsonConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidJsonConfigFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidJsonConfigFileChecksum)
        self.invalidJsonConfigFileChecksum._expectedChecksum = 123
        assert str(self.invalidJsonConfigFileChecksum) == "class not conform"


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

        for setTarget in (self.invalidJsonConfigFileChecksum.set_target_from_file, self.invalidJsonConfigFileChecksum.set_target_from_instance):
            self.invalidJsonConfigFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileChecksum.targetId == 55
            assert self.invalidJsonConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileChecksum.targetClassName == "CustomFile"
            assert self.invalidJsonConfigFileChecksum.targetClassId == 12
            assert self.invalidJsonConfigFileChecksum.targetClassCode == 0x120
            assert self.invalidJsonConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidJsonConfigFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonConfigFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonConfigFileChecksum.targetId == 55
            assert self.invalidJsonConfigFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidJsonConfigFileChecksum.lock()
        assert self.invalidJsonConfigFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidJsonConfigFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonConfigFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonConfigFileChecksum.update({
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
        assert self.invalidJsonConfigFileChecksum.targetFilePath == "data/updated.json"
        assert self.invalidJsonConfigFileChecksum.targetFileName == "updated.json"
        assert self.invalidJsonConfigFileChecksum.targetFileSize == 88
        assert self.invalidJsonConfigFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonConfigFileChecksum.targetId == 43
        assert self.invalidJsonConfigFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidJsonConfigFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidJsonConfigFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == False
                assert self.invalidJsonConfigFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidJsonConfigFileChecksum.to_dict()
        checksum = self.invalidJsonConfigFileChecksum.checksum

        assert self.invalidJsonConfigFileChecksum.update(False) == False
        assert self.invalidJsonConfigFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidJsonConfigFileChecksum.from_dict(False) == False

        with patch.object(InvalidJsonFileChecksum, 'from_dict', return_value=False):
            assert self.invalidJsonConfigFileChecksum.from_dict(data) == False

        with patch.object(InvalidJsonFileChecksum, 'to_dict', return_value=False):
            assert self.invalidJsonConfigFileChecksum.to_dict() == {}

        assert self.invalidJsonConfigFileChecksum.checksum == checksum

        self.invalidJsonConfigFileChecksum.lock()
        checksum = self.invalidJsonConfigFileChecksum.checksum
        assert self.invalidJsonConfigFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidJsonConfigFileChecksum.from_dict(data) == False
        assert self.invalidJsonConfigFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = JsonConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidJsonConfigFileChecksum.checksum

        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidJsonConfigFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidJsonConfigFileChecksum.checksum == checksum

        self.invalidJsonConfigFileChecksum.lock()
        assert self.invalidJsonConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonConfigFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessError_identity",
            event="invalid json config file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid json config file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid json config file checksum error_identity",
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
                InvalidJsonConfigFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidJsonConfigFileChecksum.__init_from_json__(instance.to_json()),
                InvalidJsonConfigFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonConfigFileChecksum, FileEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, FileError)
        assert isinstance(self.invalidJsonConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonConfigFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonFileEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonFileError)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonFileAccessError)
        assert isinstance(self.invalidJsonConfigFileChecksum, InvalidJsonFileChecksum)
        assert isinstance(self.invalidJsonConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, ConfigFileError)
        assert isinstance(self.invalidJsonConfigFileChecksum, ConfigFileAccessError)
        assert isinstance(self.invalidJsonConfigFileChecksum, InvalidConfigFileChecksum)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonConfigFileError)
        assert isinstance(self.invalidJsonConfigFileChecksum, JsonConfigFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.invalidJsonConfigFileChecksum.set_target_from_file, self.invalidJsonConfigFileChecksum.set_target_from_instance):
            self.invalidJsonConfigFileChecksum.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileChecksum.targetJsonIsValid == True
            assert self.invalidJsonConfigFileChecksum.targetJsonRootType == "object"
            assert self.invalidJsonConfigFileChecksum.targetJsonLength == 2

            checksum = self.invalidJsonConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonConfigFileChecksum.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonConfigFileChecksum()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonConfigFileChecksum, attrName, newValue)
            assert getattr(self.invalidJsonConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonConfigFileChecksum, attrName, badValue)

            assert getattr(self.invalidJsonConfigFileChecksum, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonConfigFileChecksum, attrName)
            assert getattr(self.invalidJsonConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == False
            assert self.invalidJsonConfigFileChecksum.to_dict() == {}
            assert str(self.invalidJsonConfigFileChecksum) == "class not conform"

            setattr(self.invalidJsonConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonConfigFileChecksum.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonConfigFileChecksum.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonConfigFileChecksum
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

        for setTarget in (self.invalidJsonConfigFileChecksum.set_target_from_file, self.invalidJsonConfigFileChecksum.set_target_from_instance):
            self.invalidJsonConfigFileChecksum.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileChecksum.targetConfigIsValid == True
            assert self.invalidJsonConfigFileChecksum.targetConfigFormat == "json"
            assert self.invalidJsonConfigFileChecksum.targetConfigIsComplete == True

            checksum = self.invalidJsonConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonConfigFileChecksum.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidJsonConfigFileChecksum()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileChecksum(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidJsonConfigFileChecksum, attrName, newValue)
            assert getattr(self.invalidJsonConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonConfigFileChecksum, attrName, badValue)

            assert getattr(self.invalidJsonConfigFileChecksum, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidJsonConfigFileChecksum, attrName)
            assert getattr(self.invalidJsonConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == False
            assert self.invalidJsonConfigFileChecksum.to_dict() == {}
            assert str(self.invalidJsonConfigFileChecksum) == "class not conform"

            setattr(self.invalidJsonConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidJsonConfigFileChecksum.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidJsonConfigFileChecksum.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidJsonConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonConfigFileChecksum
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.invalidJsonConfigFileChecksum.to_dict()
        checksum = self.invalidJsonConfigFileChecksum.checksum

        assert self.invalidJsonConfigFileChecksum.update("not_a_dict") == False
        assert self.invalidJsonConfigFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidJsonConfigFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidJsonConfigFileChecksum.from_dict({"targetConfigIsValid": False}) == False
        assert self.invalidJsonConfigFileChecksum.checksum == checksum

        with mock.patch.object(InvalidJsonFileChecksum, "to_dict", return_value=False):
            assert self.invalidJsonConfigFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidJsonFileChecksum, "from_dict", return_value=False):
            assert self.invalidJsonConfigFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidJsonFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonConfigFileChecksum.check_attributes_conformity() == False

        self.invalidJsonConfigFileChecksum.lock()
        assert self.invalidJsonConfigFileChecksum.update({"targetConfigIsValid": False}) == False
        assert self.invalidJsonConfigFileChecksum.from_dict(data) == False