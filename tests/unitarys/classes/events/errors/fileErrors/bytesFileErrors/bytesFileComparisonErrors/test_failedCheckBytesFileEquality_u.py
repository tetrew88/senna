"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileEquality import *

class Test_failedCheckBytesFileEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileEquality

            attribute:
                failedCheckBytesFileEquality: class to test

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
        self.failedCheckBytesFileEquality = FailedCheckBytesFileEquality(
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
            event="failed check bytes file equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesFileEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesFileEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesFileEquality, FailedCheckBytesFileEquality)
        assert isinstance(self.failedCheckBytesFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckBytesFileEquality, ClassComparisonError)
        assert isinstance(self.failedCheckBytesFileEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckBytesFileEquality, ClassError)
        assert isinstance(self.failedCheckBytesFileEquality, BytesFileError)
        assert isinstance(self.failedCheckBytesFileEquality, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileEquality, ClassEvent)
        assert isinstance(self.failedCheckBytesFileEquality, Error)
        assert isinstance(self.failedCheckBytesFileEquality, Event)
        assert isinstance(self.failedCheckBytesFileEquality, MainClass)
        assert isinstance(self.failedCheckBytesFileEquality, Exception)

        assert self.failedCheckBytesFileEquality.id == 1
        assert self.failedCheckBytesFileEquality.comparedId == 99
        assert self.failedCheckBytesFileEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckBytesFileEquality.targetId == 42
        assert self.failedCheckBytesFileEquality.eventType == "bytesFileComparisonError"
        assert self.failedCheckBytesFileEquality.event == "failed check bytes file equality"
        assert self.failedCheckBytesFileEquality.eventCode == 500
        assert self.failedCheckBytesFileEquality.classType == "FailedCheckBytesFileEquality"
        assert self.failedCheckBytesFileEquality.className == "FailedCheckBytesFileEquality"
        assert self.failedCheckBytesFileEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesFileEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileComparisonError"
        assert defaultErr.event == "failed check bytes file equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesFileEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesFileEquality):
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
            FailedCheckBytesFileEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesFileEquality.to_dict()
        createdError = FailedCheckBytesFileEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesFileEquality.to_json()
        createdError = FailedCheckBytesFileEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesFileEquality.to_bytes()
        createdError = FailedCheckBytesFileEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesFileEquality.set_target_from_file, self.failedCheckBytesFileEquality.set_target_from_instance):
            self.failedCheckBytesFileEquality.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileEquality.targetId == 55
            assert self.failedCheckBytesFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileEquality.targetClassName == "CustomFile"
            assert self.failedCheckBytesFileEquality.targetClassId == 12
            assert self.failedCheckBytesFileEquality.targetClassCode == 0x120
            assert self.failedCheckBytesFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileEquality.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesFileEquality.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesFileEquality.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesFileEquality.targetId == 55
            assert self.failedCheckBytesFileEquality.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesFileEquality.lock()
        assert self.failedCheckBytesFileEquality.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesFileEquality.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesFileEquality.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesFileEquality.update({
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
        assert self.failedCheckBytesFileEquality.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesFileEquality.targetFileName == "updated.bin"
        assert self.failedCheckBytesFileEquality.targetFileSize == 88
        assert self.failedCheckBytesFileEquality.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesFileEquality.targetId == 43
        assert self.failedCheckBytesFileEquality.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesFileEquality(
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
            event="failed check bytes file equality_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileEquality_identity",
            description="instance of failed check bytes file equality error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileEquality_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes file equality error_identity",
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
                FailedCheckBytesFileEquality.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesFileEquality.__init_from_json__(instance.to_json()),
                FailedCheckBytesFileEquality.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesFileEquality, FileEvent)
        assert isinstance(self.failedCheckBytesFileEquality, FileError)
        assert isinstance(self.failedCheckBytesFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckBytesFileEquality, FailedCheckFileEquality)
        assert isinstance(self.failedCheckBytesFileEquality, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileEquality, BytesFileError)
        assert isinstance(self.failedCheckBytesFileEquality, BytesFileComparisonError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckBytesFileEquality.set_target_from_file, self.failedCheckBytesFileEquality.set_target_from_instance):
            self.failedCheckBytesFileEquality.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileEquality.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesFileEquality.targetBytesFormat == "png"
            assert self.failedCheckBytesFileEquality.targetBytesIsBinary == True

            checksum = self.failedCheckBytesFileEquality.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesFileEquality.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesFileEquality()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileEquality(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesFileEquality, attrName, newValue)
            assert getattr(self.failedCheckBytesFileEquality, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesFileEquality, attrName, badValue)

            assert getattr(self.failedCheckBytesFileEquality, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesFileEquality, attrName)
            assert getattr(self.failedCheckBytesFileEquality, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesFileEquality, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesFileEquality, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesFileEquality.check_attributes_conformity() == False
            assert self.failedCheckBytesFileEquality.to_dict() == {}
            assert str(self.failedCheckBytesFileEquality) == "class not conform"

            setattr(self.failedCheckBytesFileEquality, f"_{attrName}", goodValue)
            assert self.failedCheckBytesFileEquality.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesFileEquality.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesFileEquality.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesFileEquality
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCheckBytesFileEquality.to_dict()
        checksum = self.failedCheckBytesFileEquality.checksum

        assert self.failedCheckBytesFileEquality.update("not_a_dict") == False
        assert self.failedCheckBytesFileEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesFileEquality.from_dict("not_a_dict") == False
        assert self.failedCheckBytesFileEquality.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileEquality.checksum == checksum

        with mock.patch.object(FailedCheckFileEquality, "to_dict", return_value=False):
            assert self.failedCheckBytesFileEquality.to_dict() == {}
        with mock.patch.object(FailedCheckFileEquality, "from_dict", return_value=False):
            assert self.failedCheckBytesFileEquality.from_dict(data) == False
        with mock.patch.object(FailedCheckFileEquality, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesFileEquality.check_attributes_conformity() == False

        self.failedCheckBytesFileEquality.lock()
        assert self.failedCheckBytesFileEquality.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileEquality.from_dict(data) == False
