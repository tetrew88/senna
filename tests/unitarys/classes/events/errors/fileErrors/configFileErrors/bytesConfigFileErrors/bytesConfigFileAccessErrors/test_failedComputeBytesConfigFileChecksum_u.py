"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedComputeBytesConfigFileChecksum import *

class Test_failedComputeBytesConfigFileChecksum_u(unittest.TestCase):
    """
        testing class of the FailedComputeBytesConfigFileChecksum

            attribute:
                failedComputeBytesConfigFileChecksum: class to test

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
        self.failedComputeBytesConfigFileChecksum = FailedComputeBytesConfigFileChecksum(
            id=1,
            accessorName="testInspector",
            accessType="checksum",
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
            event="failed compute bytes config file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedComputeBytesConfigFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedComputeBytesConfigFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedComputeFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FailedComputeBytesConfigFileChecksum)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FileAccessError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ClassAccessError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ClassAccessEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ClassError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesConfigFileError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesConfigFileEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ClassEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, Error)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, Event)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, MainClass)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, Exception)

        assert self.failedComputeBytesConfigFileChecksum.id == 1
        assert self.failedComputeBytesConfigFileChecksum.accessorName == "testInspector"
        assert self.failedComputeBytesConfigFileChecksum.accessType == "checksum"
        assert self.failedComputeBytesConfigFileChecksum.targetId == 42
        assert self.failedComputeBytesConfigFileChecksum.eventType == "bytesConfigFileAccessError"
        assert self.failedComputeBytesConfigFileChecksum.event == "failed compute bytes config file checksum"
        assert self.failedComputeBytesConfigFileChecksum.eventCode == 500
        assert self.failedComputeBytesConfigFileChecksum.classType == "FailedComputeBytesConfigFileChecksum"
        assert self.failedComputeBytesConfigFileChecksum.className == "FailedComputeBytesConfigFileChecksum"
        assert self.failedComputeBytesConfigFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedComputeBytesConfigFileChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "checksum"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileAccessError"
        assert defaultErr.event == "failed compute bytes config file checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedComputeBytesConfigFileChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedComputeBytesConfigFileChecksum):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedComputeBytesConfigFileChecksum.to_dict()
        createdError = FailedComputeBytesConfigFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedComputeBytesConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "checksum"
        assert createdError.eventType == "bytesConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedComputeBytesConfigFileChecksum.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedComputeBytesConfigFileChecksum.to_json()
        createdError = FailedComputeBytesConfigFileChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedComputeBytesConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "bytesConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedComputeBytesConfigFileChecksum.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedComputeBytesConfigFileChecksum.to_bytes()
        createdError = FailedComputeBytesConfigFileChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedComputeBytesConfigFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "bytesConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedComputeBytesConfigFileChecksum.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedComputeBytesConfigFileChecksum.set_target_from_file, self.failedComputeBytesConfigFileChecksum.set_target_from_instance):
            self.failedComputeBytesConfigFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedComputeBytesConfigFileChecksum.targetId == 55
            assert self.failedComputeBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedComputeBytesConfigFileChecksum.targetClassName == "CustomFile"
            assert self.failedComputeBytesConfigFileChecksum.targetClassId == 12
            assert self.failedComputeBytesConfigFileChecksum.targetClassCode == 0x120
            assert self.failedComputeBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedComputeBytesConfigFileChecksum.targetFileName == sourceFile.fileName
            assert self.failedComputeBytesConfigFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.failedComputeBytesConfigFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedComputeBytesConfigFileChecksum.targetId == 55
            assert self.failedComputeBytesConfigFileChecksum.targetFileSize == sourceFile.fileSize

        self.failedComputeBytesConfigFileChecksum.lock()
        assert self.failedComputeBytesConfigFileChecksum.set_target_from_file(sourceFile) == False
        assert self.failedComputeBytesConfigFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedComputeBytesConfigFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedComputeBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedComputeBytesConfigFileChecksum.update({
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
        assert self.failedComputeBytesConfigFileChecksum.targetFilePath == "data/updated.bin"
        assert self.failedComputeBytesConfigFileChecksum.targetFileName == "updated.bin"
        assert self.failedComputeBytesConfigFileChecksum.targetFileSize == 88
        assert self.failedComputeBytesConfigFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedComputeBytesConfigFileChecksum.targetId == 43
        assert self.failedComputeBytesConfigFileChecksum.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedComputeBytesConfigFileChecksum(
            accessorName="_identity",
            accessType="checksum_identity",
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
            event="failed compute bytes config file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedComputeFileChecksum_identity",
            description="instance of failed compute bytes config file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedComputeFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed compute bytes config file checksum error_identity",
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
                FailedComputeBytesConfigFileChecksum.__init_from_dict__(instance.to_dict()),
                FailedComputeBytesConfigFileChecksum.__init_from_json__(instance.to_json()),
                FailedComputeBytesConfigFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FileEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FileError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FileAccessError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FailedComputeFileChecksum)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesFileEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesFileError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesFileAccessError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FailedComputeBytesFileChecksum)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ConfigFileEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ConfigFileError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, ConfigFileAccessError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, FailedComputeConfigFileChecksum)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesConfigFileEvent)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesConfigFileError)
        assert isinstance(self.failedComputeBytesConfigFileChecksum, BytesConfigFileAccessError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedComputeBytesConfigFileChecksum.set_target_from_file, self.failedComputeBytesConfigFileChecksum.set_target_from_instance):
            self.failedComputeBytesConfigFileChecksum.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedComputeBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedComputeBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedComputeBytesConfigFileChecksum.targetBytesIsAnalyzed == True
            assert self.failedComputeBytesConfigFileChecksum.targetBytesFormat == "png"
            assert self.failedComputeBytesConfigFileChecksum.targetBytesIsBinary == True

            checksum = self.failedComputeBytesConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedComputeBytesConfigFileChecksum.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedComputeBytesConfigFileChecksum()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedComputeBytesConfigFileChecksum, attrName, newValue)
            assert getattr(self.failedComputeBytesConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedComputeBytesConfigFileChecksum, attrName, badValue)

            assert getattr(self.failedComputeBytesConfigFileChecksum, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedComputeBytesConfigFileChecksum, attrName)
            assert getattr(self.failedComputeBytesConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedComputeBytesConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedComputeBytesConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedComputeBytesConfigFileChecksum.check_attributes_conformity() == False
            assert self.failedComputeBytesConfigFileChecksum.to_dict() == {}
            assert str(self.failedComputeBytesConfigFileChecksum) == "class not conform"

            setattr(self.failedComputeBytesConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.failedComputeBytesConfigFileChecksum.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedComputeBytesConfigFileChecksum.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedComputeBytesConfigFileChecksum.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedComputeBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedComputeBytesConfigFileChecksum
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

        for setTarget in (self.failedComputeBytesConfigFileChecksum.set_target_from_file, self.failedComputeBytesConfigFileChecksum.set_target_from_instance):
            self.failedComputeBytesConfigFileChecksum.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedComputeBytesConfigFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedComputeBytesConfigFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedComputeBytesConfigFileChecksum.targetConfigIsValid == True
            assert self.failedComputeBytesConfigFileChecksum.targetConfigFormat == "bytes"
            assert self.failedComputeBytesConfigFileChecksum.targetConfigIsComplete == True

            checksum = self.failedComputeBytesConfigFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedComputeBytesConfigFileChecksum.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedComputeBytesConfigFileChecksum()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedComputeBytesConfigFileChecksum(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedComputeBytesConfigFileChecksum, attrName, newValue)
            assert getattr(self.failedComputeBytesConfigFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedComputeBytesConfigFileChecksum, attrName, badValue)

            assert getattr(self.failedComputeBytesConfigFileChecksum, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedComputeBytesConfigFileChecksum, attrName)
            assert getattr(self.failedComputeBytesConfigFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedComputeBytesConfigFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedComputeBytesConfigFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedComputeBytesConfigFileChecksum.check_attributes_conformity() == False
            assert self.failedComputeBytesConfigFileChecksum.to_dict() == {}
            assert str(self.failedComputeBytesConfigFileChecksum) == "class not conform"

            setattr(self.failedComputeBytesConfigFileChecksum, f"_{attrName}", goodValue)
            assert self.failedComputeBytesConfigFileChecksum.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedComputeBytesConfigFileChecksum.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedComputeBytesConfigFileChecksum.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedComputeBytesConfigFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedComputeBytesConfigFileChecksum
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedComputeBytesConfigFileChecksum.to_dict()
        checksum = self.failedComputeBytesConfigFileChecksum.checksum

        assert self.failedComputeBytesConfigFileChecksum.update("not_a_dict") == False
        assert self.failedComputeBytesConfigFileChecksum.update({"unknownKey": 1}) == False
        assert self.failedComputeBytesConfigFileChecksum.from_dict("not_a_dict") == False
        assert self.failedComputeBytesConfigFileChecksum.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedComputeBytesConfigFileChecksum.checksum == checksum

        with mock.patch.object(FailedComputeBytesFileChecksum, "to_dict", return_value=False):
            assert self.failedComputeBytesConfigFileChecksum.to_dict() == {}
        with mock.patch.object(FailedComputeBytesFileChecksum, "from_dict", return_value=False):
            assert self.failedComputeBytesConfigFileChecksum.from_dict(data) == False
        with mock.patch.object(FailedComputeBytesFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.failedComputeBytesConfigFileChecksum.check_attributes_conformity() == False

        self.failedComputeBytesConfigFileChecksum.lock()
        assert self.failedComputeBytesConfigFileChecksum.update({"targetConfigIsValid": False}) == False
        assert self.failedComputeBytesConfigFileChecksum.from_dict(data) == False