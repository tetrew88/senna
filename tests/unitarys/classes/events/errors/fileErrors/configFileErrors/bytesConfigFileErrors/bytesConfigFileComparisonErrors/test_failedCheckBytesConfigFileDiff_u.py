"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileDiff import *

class Test_failedCheckBytesConfigFileDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileDiff

            attribute:
                failedCheckBytesConfigFileDiff: class to test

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
        self.failedCheckBytesConfigFileDiff = FailedCheckBytesConfigFileDiff(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="bytesConfigFileComparisonError",
            event="failed check bytes config file diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesConfigFileDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesConfigFileDiff",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileDiffTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesConfigFileDiff, FailedCheckBytesConfigFileDiff)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ClassComparisonError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ClassError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ClassEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, Error)
        assert isinstance(self.failedCheckBytesConfigFileDiff, Event)
        assert isinstance(self.failedCheckBytesConfigFileDiff, MainClass)
        assert isinstance(self.failedCheckBytesConfigFileDiff, Exception)

        assert self.failedCheckBytesConfigFileDiff.id == 1
        assert self.failedCheckBytesConfigFileDiff.comparedId == 99
        assert self.failedCheckBytesConfigFileDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckBytesConfigFileDiff.targetId == 42
        assert self.failedCheckBytesConfigFileDiff.eventType == "bytesConfigFileComparisonError"
        assert self.failedCheckBytesConfigFileDiff.event == "failed check bytes config file diff"
        assert self.failedCheckBytesConfigFileDiff.eventCode == 500
        assert self.failedCheckBytesConfigFileDiff.classType == "FailedCheckBytesConfigFileDiff"
        assert self.failedCheckBytesConfigFileDiff.className == "FailedCheckBytesConfigFileDiff"
        assert self.failedCheckBytesConfigFileDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesConfigFileDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileComparisonError"
        assert defaultErr.event == "failed check bytes config file diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesConfigFileDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesConfigFileDiff):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            FailedCheckBytesConfigFileDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesConfigFileDiff.to_dict()
        createdError = FailedCheckBytesConfigFileDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesConfigFileDiff.to_json()
        createdError = FailedCheckBytesConfigFileDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesConfigFileDiff.to_bytes()
        createdError = FailedCheckBytesConfigFileDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesConfigFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesConfigFileDiff.set_target_from_file, self.failedCheckBytesConfigFileDiff.set_target_from_instance):
            self.failedCheckBytesConfigFileDiff.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileDiff.targetId == 55
            assert self.failedCheckBytesConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileDiff.targetClassName == "CustomFile"
            assert self.failedCheckBytesConfigFileDiff.targetClassId == 12
            assert self.failedCheckBytesConfigFileDiff.targetClassCode == 0x120
            assert self.failedCheckBytesConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileDiff.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesConfigFileDiff.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesConfigFileDiff.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesConfigFileDiff.targetId == 55
            assert self.failedCheckBytesConfigFileDiff.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesConfigFileDiff.lock()
        assert self.failedCheckBytesConfigFileDiff.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesConfigFileDiff.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesConfigFileDiff.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesConfigFileDiff.update({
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
        assert self.failedCheckBytesConfigFileDiff.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesConfigFileDiff.targetFileName == "updated.bin"
        assert self.failedCheckBytesConfigFileDiff.targetFileSize == 88
        assert self.failedCheckBytesConfigFileDiff.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesConfigFileDiff.targetId == 43
        assert self.failedCheckBytesConfigFileDiff.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesConfigFileDiff(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="failed check bytes config file diff_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileDiff_identity",
            description="instance of failed check bytes config file diff error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileDiff_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes config file diff error_identity",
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
                FailedCheckBytesConfigFileDiff.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesConfigFileDiff.__init_from_json__(instance.to_json()),
                FailedCheckBytesConfigFileDiff.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesConfigFileDiff, FileEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FileError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FailedCheckFileDiff)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesFileError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesFileComparisonError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FailedCheckBytesFileDiff)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, ConfigFileComparisonError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, FailedCheckConfigFileDiff)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileDiff, BytesConfigFileComparisonError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesConfigFileDiff.set_target_from_file, self.failedCheckBytesConfigFileDiff.set_target_from_instance):
            self.failedCheckBytesConfigFileDiff.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileDiff.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesConfigFileDiff.targetBytesFormat == "png"
            assert self.failedCheckBytesConfigFileDiff.targetBytesIsBinary == True

            checksum = self.failedCheckBytesConfigFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileDiff.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesConfigFileDiff()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileDiff, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileDiff, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileDiff, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileDiff, attrName)
            assert getattr(self.failedCheckBytesConfigFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileDiff.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileDiff.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileDiff) == "class not conform"

            setattr(self.failedCheckBytesConfigFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileDiff.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileDiff.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesConfigFileDiff.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileDiff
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

        for setTarget in (self.failedCheckBytesConfigFileDiff.set_target_from_file, self.failedCheckBytesConfigFileDiff.set_target_from_instance):
            self.failedCheckBytesConfigFileDiff.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileDiff.targetConfigIsValid == True
            assert self.failedCheckBytesConfigFileDiff.targetConfigFormat == "bytes"
            assert self.failedCheckBytesConfigFileDiff.targetConfigIsComplete == True

            checksum = self.failedCheckBytesConfigFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileDiff.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckBytesConfigFileDiff()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileDiff(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileDiff, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileDiff, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileDiff, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileDiff, attrName)
            assert getattr(self.failedCheckBytesConfigFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileDiff.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileDiff.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileDiff) == "class not conform"

            setattr(self.failedCheckBytesConfigFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileDiff.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileDiff.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckBytesConfigFileDiff.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckBytesConfigFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileDiff
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckBytesConfigFileDiff.to_dict()
        checksum = self.failedCheckBytesConfigFileDiff.checksum

        assert self.failedCheckBytesConfigFileDiff.update("not_a_dict") == False
        assert self.failedCheckBytesConfigFileDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesConfigFileDiff.from_dict("not_a_dict") == False
        assert self.failedCheckBytesConfigFileDiff.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileDiff.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileDiff, "to_dict", return_value=False):
            assert self.failedCheckBytesConfigFileDiff.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileDiff, "from_dict", return_value=False):
            assert self.failedCheckBytesConfigFileDiff.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileDiff, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesConfigFileDiff.check_attributes_conformity() == False

        self.failedCheckBytesConfigFileDiff.lock()
        assert self.failedCheckBytesConfigFileDiff.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileDiff.from_dict(data) == False