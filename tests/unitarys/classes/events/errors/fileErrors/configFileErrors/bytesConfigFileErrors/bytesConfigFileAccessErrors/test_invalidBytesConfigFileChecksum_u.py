"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFileChecksum import *

class Test_invalidBytesConfigFileChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidBytesConfigFileChecksum

            attribute:
                invalidBytesConfigFileChecksum: class to test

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
        self.invalidBytesConfigFileChecksum = InvalidBytesConfigFileChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileAccessError",
            event="invalid bytes config file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidBytesConfigFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidBytesConfigFileChecksum",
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
        assert isinstance(self.invalidBytesConfigFileChecksum, InvalidBytesConfigFileChecksum)
        assert isinstance(self.invalidBytesConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidBytesConfigFileChecksum, ClassAccessError)
        assert isinstance(self.invalidBytesConfigFileChecksum, ClassAccessEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, ClassError)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesConfigFileError)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, ClassEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, Error)
        assert isinstance(self.invalidBytesConfigFileChecksum, Event)
        assert isinstance(self.invalidBytesConfigFileChecksum, MainClass)
        assert isinstance(self.invalidBytesConfigFileChecksum, Exception)

        assert self.invalidBytesConfigFileChecksum.expectedChecksum == "a" * 64
        assert self.invalidBytesConfigFileChecksum.actualChecksum == "b" * 64
        assert self.invalidBytesConfigFileChecksum.accessType == "verify"
        assert self.invalidBytesConfigFileChecksum.eventType == "bytesConfigFileAccessError"
        assert self.invalidBytesConfigFileChecksum.eventCode == 422
        assert self.invalidBytesConfigFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidBytesConfigFileChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "bytesConfigFileAccessError"
        assert defaultErr.event == "invalid bytes config file checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidBytesConfigFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidBytesConfigFileChecksum.expectedChecksum = "c" * 64
        assert self.invalidBytesConfigFileChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidBytesConfigFileChecksum.expectedChecksum = 123

        self.invalidBytesConfigFileChecksum.actualChecksum = "d" * 64
        assert self.invalidBytesConfigFileChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidBytesConfigFileChecksum.actualChecksum = 123

        self.invalidBytesConfigFileChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidBytesConfigFileChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidBytesConfigFileChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidBytesConfigFileChecksum.to_dict()
        createdError = InvalidBytesConfigFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidBytesConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidBytesConfigFileChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidBytesConfigFileChecksum.__init_from_json__(self.invalidBytesConfigFileChecksum.to_json())
        assert isinstance(createdError, InvalidBytesConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidBytesConfigFileChecksum.__init_from_bytes__(self.invalidBytesConfigFileChecksum.to_bytes())
        assert isinstance(createdError, InvalidBytesConfigFileChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidBytesConfigFileChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidBytesConfigFileChecksum.check_actualChecksum_conformity() == True
        assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == True

        target = BytesConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidBytesConfigFileChecksum.targetId == 99
        assert self.invalidBytesConfigFileChecksum.expectedChecksum == "f" * 64
        assert self.invalidBytesConfigFileChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidBytesConfigFileChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidBytesConfigFileChecksum.expectedChecksum == "1" * 64
        assert self.invalidBytesConfigFileChecksum.actualChecksum == "2" * 64

        assert self.invalidBytesConfigFileChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidBytesConfigFileChecksum.subEvent == "parentUpdated"

        exported = self.invalidBytesConfigFileChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidBytesConfigFileChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidBytesConfigFileChecksum)
        self.invalidBytesConfigFileChecksum._expectedChecksum = 123
        assert str(self.invalidBytesConfigFileChecksum) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidBytesConfigFileChecksum.set_target_from_file, self.invalidBytesConfigFileChecksum.set_target_from_instance):
            self.invalidBytesConfigFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileChecksum.targetId == 55
            assert self.invalidBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileChecksum.targetClassName == "CustomFile"
            assert self.invalidBytesConfigFileChecksum.targetClassId == 12
            assert self.invalidBytesConfigFileChecksum.targetClassCode == 0x120
            assert self.invalidBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileChecksum.targetFileName == sourceFile.fileName
            assert self.invalidBytesConfigFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.invalidBytesConfigFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidBytesConfigFileChecksum.targetId == 55
            assert self.invalidBytesConfigFileChecksum.targetFileSize == sourceFile.fileSize

        self.invalidBytesConfigFileChecksum.lock()
        assert self.invalidBytesConfigFileChecksum.set_target_from_file(sourceFile) == False
        assert self.invalidBytesConfigFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidBytesConfigFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidBytesConfigFileChecksum.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidBytesConfigFileChecksum.targetFilePath == "data/updated.bin"
        assert self.invalidBytesConfigFileChecksum.targetFileName == "updated.bin"
        assert self.invalidBytesConfigFileChecksum.targetFileSize == 88
        assert self.invalidBytesConfigFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidBytesConfigFileChecksum.targetId == 43
        assert self.invalidBytesConfigFileChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FileAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidBytesConfigFileChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidBytesConfigFileChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == False
                assert self.invalidBytesConfigFileChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidBytesConfigFileChecksum.to_dict()
        checksum = self.invalidBytesConfigFileChecksum.checksum

        assert self.invalidBytesConfigFileChecksum.update(False) == False
        assert self.invalidBytesConfigFileChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidBytesConfigFileChecksum.from_dict(False) == False

        with patch.object(InvalidBytesFileChecksum, 'from_dict', return_value=False):
            assert self.invalidBytesConfigFileChecksum.from_dict(data) == False

        with patch.object(InvalidBytesFileChecksum, 'to_dict', return_value=False):
            assert self.invalidBytesConfigFileChecksum.to_dict() == {}

        assert self.invalidBytesConfigFileChecksum.checksum == checksum

        self.invalidBytesConfigFileChecksum.lock()
        checksum = self.invalidBytesConfigFileChecksum.checksum
        assert self.invalidBytesConfigFileChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidBytesConfigFileChecksum.from_dict(data) == False
        assert self.invalidBytesConfigFileChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = BytesConfigFile(id=99, className="SensorFile", classId=10, classCode=0x100)
        checksum = self.invalidBytesConfigFileChecksum.checksum

        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum("not_a_file", "0" * 64) == False
        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidBytesConfigFileChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidBytesConfigFileChecksum.checksum == checksum

        self.invalidBytesConfigFileChecksum.lock()
        assert self.invalidBytesConfigFileChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesConfigFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="invalid bytes config file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid bytes config file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid bytes config file checksum error_identity",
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
                InvalidBytesConfigFileChecksum.__init_from_dict__(instance.to_dict()),
                InvalidBytesConfigFileChecksum.__init_from_json__(instance.to_json()),
                InvalidBytesConfigFileChecksum.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.invalidBytesConfigFileChecksum, FileEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, FileError)
        assert isinstance(self.invalidBytesConfigFileChecksum, FileAccessError)
        assert isinstance(self.invalidBytesConfigFileChecksum, InvalidFileChecksum)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesFileEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesFileError)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesFileAccessError)
        assert isinstance(self.invalidBytesConfigFileChecksum, InvalidBytesFileChecksum)
        assert isinstance(self.invalidBytesConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, ConfigFileError)
        assert isinstance(self.invalidBytesConfigFileChecksum, ConfigFileAccessError)
        assert isinstance(self.invalidBytesConfigFileChecksum, InvalidConfigFileChecksum)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesConfigFileError)
        assert isinstance(self.invalidBytesConfigFileChecksum, BytesConfigFileAccessError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.invalidBytesConfigFileChecksum.set_target_from_file, self.invalidBytesConfigFileChecksum.set_target_from_instance):
            self.invalidBytesConfigFileChecksum.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileChecksum.targetBytesIsAnalyzed == True
            assert self.invalidBytesConfigFileChecksum.targetBytesFormat == "png"
            assert self.invalidBytesConfigFileChecksum.targetBytesIsBinary == True

            checksum = self.invalidBytesConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesConfigFileChecksum.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = InvalidBytesConfigFileChecksum()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesConfigFileChecksum, attrName, newValue)
            assert getattr(self.invalidBytesConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesConfigFileChecksum, attrName, badValue)

            assert getattr(self.invalidBytesConfigFileChecksum, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesConfigFileChecksum, attrName)
            assert getattr(self.invalidBytesConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == False
            assert self.invalidBytesConfigFileChecksum.to_dict() == {}
            assert str(self.invalidBytesConfigFileChecksum) == "class not conform"

            setattr(self.invalidBytesConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.invalidBytesConfigFileChecksum.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.invalidBytesConfigFileChecksum.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = InvalidBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesConfigFileChecksum
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.invalidBytesConfigFileChecksum.set_target_from_file, self.invalidBytesConfigFileChecksum.set_target_from_instance):
            self.invalidBytesConfigFileChecksum.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileChecksum.targetConfigIsValid == True
            assert self.invalidBytesConfigFileChecksum.targetConfigFormat == "bytes"
            assert self.invalidBytesConfigFileChecksum.targetConfigIsComplete == True

            checksum = self.invalidBytesConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesConfigFileChecksum.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidBytesConfigFileChecksum()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileChecksum(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesConfigFileChecksum, attrName, newValue)
            assert getattr(self.invalidBytesConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesConfigFileChecksum, attrName, badValue)

            assert getattr(self.invalidBytesConfigFileChecksum, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesConfigFileChecksum, attrName)
            assert getattr(self.invalidBytesConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == False
            assert self.invalidBytesConfigFileChecksum.to_dict() == {}
            assert str(self.invalidBytesConfigFileChecksum) == "class not conform"

            setattr(self.invalidBytesConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidBytesConfigFileChecksum.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidBytesConfigFileChecksum.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesConfigFileChecksum
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.invalidBytesConfigFileChecksum.to_dict()
        checksum = self.invalidBytesConfigFileChecksum.checksum

        assert self.invalidBytesConfigFileChecksum.update("not_a_dict") == False
        assert self.invalidBytesConfigFileChecksum.update({"unknownKey": 1}) == False
        assert self.invalidBytesConfigFileChecksum.from_dict("not_a_dict") == False
        assert self.invalidBytesConfigFileChecksum.from_dict({"targetConfigIsValid": False}) == False
        assert self.invalidBytesConfigFileChecksum.checksum == checksum

        with mock.patch.object(InvalidBytesFileChecksum, "to_dict", return_value=False):
            assert self.invalidBytesConfigFileChecksum.to_dict() == {}
        with mock.patch.object(InvalidBytesFileChecksum, "from_dict", return_value=False):
            assert self.invalidBytesConfigFileChecksum.from_dict(data) == False
        with mock.patch.object(InvalidBytesFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.invalidBytesConfigFileChecksum.check_attributes_conformity() == False

        self.invalidBytesConfigFileChecksum.lock()
        assert self.invalidBytesConfigFileChecksum.update({"targetConfigIsValid": False}) == False
        assert self.invalidBytesConfigFileChecksum.from_dict(data) == False