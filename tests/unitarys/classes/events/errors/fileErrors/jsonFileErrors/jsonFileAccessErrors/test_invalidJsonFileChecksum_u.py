"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileChecksum import *

class Test_invalidJsonFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidJsonFileChecksum

            attribute:
                invalidJsonFileChecksum: class to test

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
        self.invalidJsonFileChecksum = InvalidJsonFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileAccessError",
            event="invalid json file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidJsonFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonFileChecksum",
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
        assert isinstance(self.invalidJsonFileChecksum, InvalidJsonFileChecksum)
        assert isinstance(self.invalidJsonFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonFileChecksum, ClassAccessError)
        assert isinstance(self.invalidJsonFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidJsonFileChecksum, ClassError)
        assert isinstance(self.invalidJsonFileChecksum, JsonFileError)
        assert isinstance(self.invalidJsonFileChecksum, JsonFileEvent)
        assert isinstance(self.invalidJsonFileChecksum, ClassEvent)
        assert isinstance(self.invalidJsonFileChecksum, Error)
        assert isinstance(self.invalidJsonFileChecksum, Event)
        assert isinstance(self.invalidJsonFileChecksum, MainClass)
        assert isinstance(self.invalidJsonFileChecksum, Exception)

        assert self.invalidJsonFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidJsonFileChecksum.actualChecksum == "b" * 64
        assert self.invalidJsonFileChecksum.accessType == "verify"
        assert self.invalidJsonFileChecksum.eventType == "jsonFileAccessError"
        assert self.invalidJsonFileChecksum.eventCode == 422
        assert self.invalidJsonFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "invalid json file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidJsonFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidJsonFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonFileChecksum.expectedChecksum = 123

        self.invalidJsonFileChecksum.actualChecksum = "d" * 64
        assert self.invalidJsonFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidJsonFileChecksum.actualChecksum = 123

        self.invalidJsonFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidJsonFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidJsonFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonFileChecksum.to_dict()
        createdError = InvalidJsonFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidJsonFileChecksum.__init_from_json__(self.invalidJsonFileChecksum.to_json())
        assert isinstance(createdError, InvalidJsonFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidJsonFileChecksum.__init_from_bytes__(self.invalidJsonFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidJsonFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidJsonFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidJsonFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidJsonFileChecksum.check_attributes_conformity() == True

        target = JsonFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidJsonFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidJsonFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidJsonFileChecksum.targetId == 99
        assert self.invalidJsonFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidJsonFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidJsonFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidJsonFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidJsonFileChecksum.actualChecksum == "2" * 64

        assert self.invalidJsonFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidJsonFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidJsonFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidJsonFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidJsonFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidJsonFileChecksum)
        self.invalidJsonFileChecksum._expectedChecksum = 123
        assert str(self.invalidJsonFileChecksum) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidJsonFileChecksum.set_target_from_file, self.invalidJsonFileChecksum.set_target_from_instance):
            self.invalidJsonFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileChecksum.targetId == 55
            assert self.invalidJsonFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileChecksum.targetClassName == "CustomFile"
            assert self.invalidJsonFileChecksum.targetClassId == 12
            assert self.invalidJsonFileChecksum.targetClassCode == 0x120
            assert self.invalidJsonFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidJsonFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonFileChecksum.targetId == 55
            assert self.invalidJsonFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidJsonFileChecksum.lock()
        assert self.invalidJsonFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidJsonFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonFileChecksum.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidJsonFileChecksum.targetFilePath == "data/updated.json"
        assert self.invalidJsonFileChecksum.targetFileName == "updated.json"
        assert self.invalidJsonFileChecksum.targetFileSize == 88
        assert self.invalidJsonFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonFileChecksum.targetId == 43
        assert self.invalidJsonFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidJsonFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidJsonFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidJsonFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidJsonFileChecksum.check_attributes_conformity() == False
                assert self.invalidJsonFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidJsonFileChecksum.to_dict()
        checksum = self.invalidJsonFileChecksum.checksum

        assert self.invalidJsonFileChecksum.update(False) == False
        assert self.invalidJsonFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidJsonFileChecksum.from_dict(False) == False

        with patch.object(InvalidFileChecksum, 'from_dict', return_value=False):
            assert self.invalidJsonFileChecksum.from_dict(data) == False

        with patch.object(InvalidFileChecksum, 'to_dict', return_value=False):
            assert self.invalidJsonFileChecksum.to_dict() == {}

        assert self.invalidJsonFileChecksum.checksum == checksum

        self.invalidJsonFileChecksum.lock()
        checksum = self.invalidJsonFileChecksum.checksum
        assert self.invalidJsonFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidJsonFileChecksum.from_dict(data) == False
        assert self.invalidJsonFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = JsonFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidJsonFileChecksum.checksum

        assert self.invalidJsonFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidJsonFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidJsonFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidJsonFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidJsonFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidJsonFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidJsonFileChecksum.checksum == checksum

        self.invalidJsonFileChecksum.lock()
        assert self.invalidJsonFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="invalid json file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid json file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid json file checksum error_identity",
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
                InvalidJsonFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidJsonFileChecksum.__init_from_json__(instance.to_json()),
                InvalidJsonFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonFileChecksum, FileEvent)
        assert isinstance(self.invalidJsonFileChecksum, FileError)
        assert isinstance(self.invalidJsonFileChecksum, FileAccessError)
        assert isinstance(self.invalidJsonFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidJsonFileChecksum, JsonFileEvent)
        assert isinstance(self.invalidJsonFileChecksum, JsonFileError)
        assert isinstance(self.invalidJsonFileChecksum, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidJsonFileChecksum.set_target_from_file, self.invalidJsonFileChecksum.set_target_from_instance):
            self.invalidJsonFileChecksum.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileChecksum.targetJsonIsValid == True
            assert self.invalidJsonFileChecksum.targetJsonRootType == "object"
            assert self.invalidJsonFileChecksum.targetJsonLength == 2

            checksum = self.invalidJsonFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonFileChecksum.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonFileChecksum()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileChecksum(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonFileChecksum, attrName, newValue)
            assert getattr(self.invalidJsonFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonFileChecksum, attrName, badValue)

            assert getattr(self.invalidJsonFileChecksum, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonFileChecksum, attrName)
            assert getattr(self.invalidJsonFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonFileChecksum.check_attributes_conformity() == False
            assert self.invalidJsonFileChecksum.to_dict() == {}
            assert str(self.invalidJsonFileChecksum) == "class not conform"

            setattr(self.invalidJsonFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidJsonFileChecksum.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonFileChecksum.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonFileChecksum.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonFileChecksum
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.invalidJsonFileChecksum.to_dict()
        checksum = self.invalidJsonFileChecksum.checksum

        assert self.invalidJsonFileChecksum.update("not_a_dict") == False
        assert self.invalidJsonFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidJsonFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidJsonFileChecksum.from_dict({"targetJsonIsValid": False}) == False
        assert self.invalidJsonFileChecksum.checksum == checksum

        with mock.patch.object(InvalidFileChecksum, "to_dict", return_value=False):
            assert self.invalidJsonFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidFileChecksum, "from_dict", return_value=False):
            assert self.invalidJsonFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonFileChecksum.check_attributes_conformity() == False

        self.invalidJsonFileChecksum.lock()
        assert self.invalidJsonFileChecksum.update({"targetJsonIsValid": False}) == False
        assert self.invalidJsonFileChecksum.from_dict(data) == False
