"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileDiff import *

class Test_failedCheckBytesFileDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileDiff

            attribute:
                failedCheckBytesFileDiff: class to test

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
        self.failedCheckBytesFileDiff = FailedCheckBytesFileDiff(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileComparisonError",
            event="failed check bytes file diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesFileDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesFileDiff",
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
        assert isinstance(self.failedCheckBytesFileDiff, FailedCheckBytesFileDiff)
        assert isinstance(self.failedCheckBytesFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesFileDiff, ClassComparisonError)
        assert isinstance(self.failedCheckBytesFileDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckBytesFileDiff, ClassError)
        assert isinstance(self.failedCheckBytesFileDiff, BytesFileError)
        assert isinstance(self.failedCheckBytesFileDiff, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileDiff, ClassEvent)
        assert isinstance(self.failedCheckBytesFileDiff, Error)
        assert isinstance(self.failedCheckBytesFileDiff, Event)
        assert isinstance(self.failedCheckBytesFileDiff, MainClass)
        assert isinstance(self.failedCheckBytesFileDiff, Exception)

        assert self.failedCheckBytesFileDiff.id == 1
        assert self.failedCheckBytesFileDiff.comparedId == 99
        assert self.failedCheckBytesFileDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckBytesFileDiff.targetId == 42
        assert self.failedCheckBytesFileDiff.eventType == "bytesFileComparisonError"
        assert self.failedCheckBytesFileDiff.event == "failed check bytes file diff"
        assert self.failedCheckBytesFileDiff.eventCode == 500
        assert self.failedCheckBytesFileDiff.classType == "FailedCheckBytesFileDiff"
        assert self.failedCheckBytesFileDiff.className == "FailedCheckBytesFileDiff"
        assert self.failedCheckBytesFileDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesFileDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileComparisonError"
        assert defaultErr.event == "failed check bytes file diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesFileDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesFileDiff):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesFileDiff.to_dict()
        createdError = FailedCheckBytesFileDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesFileDiff.to_json()
        createdError = FailedCheckBytesFileDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesFileDiff.to_bytes()
        createdError = FailedCheckBytesFileDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedCheckBytesFileDiff.set_target_from_file, self.failedCheckBytesFileDiff.set_target_from_instance):
            self.failedCheckBytesFileDiff.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileDiff.targetId == 55
            assert self.failedCheckBytesFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileDiff.targetClassName == "CustomFile"
            assert self.failedCheckBytesFileDiff.targetClassId == 12
            assert self.failedCheckBytesFileDiff.targetClassCode == 0x120
            assert self.failedCheckBytesFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileDiff.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesFileDiff.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesFileDiff.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesFileDiff.targetId == 55
            assert self.failedCheckBytesFileDiff.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesFileDiff.lock()
        assert self.failedCheckBytesFileDiff.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesFileDiff.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesFileDiff.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesFileDiff.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckBytesFileDiff.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesFileDiff.targetFileName == "updated.bin"
        assert self.failedCheckBytesFileDiff.targetFileSize == 88
        assert self.failedCheckBytesFileDiff.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesFileDiff.targetId == 43
        assert self.failedCheckBytesFileDiff.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesFileDiff(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed check bytes file diff_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileDiff_identity",
            description="instance of failed check bytes file diff error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileDiff_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes file diff error_identity",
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
                FailedCheckBytesFileDiff.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesFileDiff.__init_from_json__(instance.to_json()),
                FailedCheckBytesFileDiff.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesFileDiff, FileEvent)
        assert isinstance(self.failedCheckBytesFileDiff, FileError)
        assert isinstance(self.failedCheckBytesFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesFileDiff, FailedCheckFileDiff)
        assert isinstance(self.failedCheckBytesFileDiff, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileDiff, BytesFileError)
        assert isinstance(self.failedCheckBytesFileDiff, BytesFileComparisonError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckBytesFileDiff.set_target_from_file, self.failedCheckBytesFileDiff.set_target_from_instance):
            self.failedCheckBytesFileDiff.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileDiff.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesFileDiff.targetBytesFormat == "png"
            assert self.failedCheckBytesFileDiff.targetBytesIsBinary == True

            checksum = self.failedCheckBytesFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesFileDiff.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesFileDiff()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileDiff(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesFileDiff, attrName, newValue)
            assert getattr(self.failedCheckBytesFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesFileDiff, attrName, badValue)

            assert getattr(self.failedCheckBytesFileDiff, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesFileDiff, attrName)
            assert getattr(self.failedCheckBytesFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesFileDiff.check_attributes_conformity() == False
            assert self.failedCheckBytesFileDiff.to_dict() == {}
            assert str(self.failedCheckBytesFileDiff) == "class not conform"

            setattr(self.failedCheckBytesFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckBytesFileDiff.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesFileDiff.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesFileDiff.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesFileDiff
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCheckBytesFileDiff.to_dict()
        checksum = self.failedCheckBytesFileDiff.checksum

        assert self.failedCheckBytesFileDiff.update("not_a_dict") == False
        assert self.failedCheckBytesFileDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesFileDiff.from_dict("not_a_dict") == False
        assert self.failedCheckBytesFileDiff.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileDiff.checksum == checksum

        with mock.patch.object(FailedCheckFileDiff, "to_dict", return_value=False):
            assert self.failedCheckBytesFileDiff.to_dict() == {}
        with mock.patch.object(FailedCheckFileDiff, "from_dict", return_value=False):
            assert self.failedCheckBytesFileDiff.from_dict(data) == False
        with mock.patch.object(FailedCheckFileDiff, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesFileDiff.check_attributes_conformity() == False

        self.failedCheckBytesFileDiff.lock()
        assert self.failedCheckBytesFileDiff.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileDiff.from_dict(data) == False
