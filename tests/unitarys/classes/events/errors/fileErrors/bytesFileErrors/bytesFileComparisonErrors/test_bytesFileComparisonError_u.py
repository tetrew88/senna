"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.bytesFileComparisonError import *

class Test_bytesFileComparisonError_u(unittest.TestCase):
    """
        testing class of the BytesFileComparisonError

            attribute:
                bytesFileComparisonError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileComparisonError = BytesFileComparisonError(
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
            event="bytes file comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileComparisonError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileComparisonErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileComparisonError, BytesFileComparisonError)
        assert isinstance(self.bytesFileComparisonError, ClassComparisonError)
        assert isinstance(self.bytesFileComparisonError, ClassComparisonEvent)
        assert isinstance(self.bytesFileComparisonError, ClassError)
        assert isinstance(self.bytesFileComparisonError, BytesFileError)
        assert isinstance(self.bytesFileComparisonError, BytesFileEvent)
        assert isinstance(self.bytesFileComparisonError, ClassEvent)
        assert isinstance(self.bytesFileComparisonError, Error)
        assert isinstance(self.bytesFileComparisonError, Event)
        assert isinstance(self.bytesFileComparisonError, MainClass)
        assert isinstance(self.bytesFileComparisonError, Exception)

        assert self.bytesFileComparisonError.id == 1
        assert self.bytesFileComparisonError.comparedId == 99
        assert self.bytesFileComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.bytesFileComparisonError.targetId == 42
        assert self.bytesFileComparisonError.eventType == "bytesFileComparisonError"
        assert self.bytesFileComparisonError.event == "bytes file comparison error"
        assert self.bytesFileComparisonError.eventCode == 500
        assert self.bytesFileComparisonError.classType == "BytesFileComparisonError"
        assert self.bytesFileComparisonError.className == "BytesFileComparisonError"
        assert self.bytesFileComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileComparisonError"
        assert defaultErr.event == "bytes file comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileComparisonError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileComparisonError):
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
            BytesFileComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileComparisonError.to_dict()
        createdError = BytesFileComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileComparisonError)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileComparisonError.to_json()
        createdError = BytesFileComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileComparisonError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileComparisonError.to_bytes()
        createdError = BytesFileComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileComparisonError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileComparisonError.set_target_from_file, self.bytesFileComparisonError.set_target_from_instance):
            self.bytesFileComparisonError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileComparisonError.targetId == 55
            assert self.bytesFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileComparisonError.targetClassName == "CustomFile"
            assert self.bytesFileComparisonError.targetClassId == 12
            assert self.bytesFileComparisonError.targetClassCode == 0x120
            assert self.bytesFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.bytesFileComparisonError.targetFileName == sourceFile.fileName
            assert self.bytesFileComparisonError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileComparisonError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileComparisonError.targetId == 55
            assert self.bytesFileComparisonError.targetFileSize == sourceFile.fileSize

        self.bytesFileComparisonError.lock()
        assert self.bytesFileComparisonError.set_target_from_file(sourceFile) == False
        assert self.bytesFileComparisonError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileComparisonError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileComparisonError.update({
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
        assert self.bytesFileComparisonError.targetFilePath == "data/updated.bin"
        assert self.bytesFileComparisonError.targetFileName == "updated.bin"
        assert self.bytesFileComparisonError.targetFileSize == 88
        assert self.bytesFileComparisonError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileComparisonError.targetId == 43
        assert self.bytesFileComparisonError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileComparisonError, attrName, new=badValue):
                assert self.bytesFileComparisonError.check_attributes_conformity() == False
                assert self.bytesFileComparisonError.to_dict() == {}
                assert str(self.bytesFileComparisonError) == "class not conform"

        with patch.object(ClassComparisonError, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileComparisonError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileComparisonError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesFileComparisonError.to_dict()
        checksum = self.bytesFileComparisonError.checksum

        assert self.bytesFileComparisonError.update(False) == False
        assert self.bytesFileComparisonError.update({"unknownOnly": 123}) == False
        assert self.bytesFileComparisonError.from_dict(False) == False
        assert self.bytesFileComparisonError.from_dict({"bad": "dict"}) == False

        with patch.object(FileComparisonError, 'from_dict', return_value=False):
            assert self.bytesFileComparisonError.from_dict(data) == False

        with patch.object(FileComparisonError, 'to_dict', return_value=False):
            assert self.bytesFileComparisonError.to_dict() == {}

        assert self.bytesFileComparisonError.checksum == checksum

        self.bytesFileComparisonError.lock()
        checksum = self.bytesFileComparisonError.checksum
        assert self.bytesFileComparisonError.update({"targetFileSize": 999}) == False
        assert self.bytesFileComparisonError.from_dict(data) == False
        assert self.bytesFileComparisonError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileComparisonError(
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
            event="bytes file comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileComparisonError_identity",
            description="instance of bytes file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes file comparison error of the core_identity",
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
                BytesFileComparisonError.__init_from_dict__(instance.to_dict()),
                BytesFileComparisonError.__init_from_json__(instance.to_json()),
                BytesFileComparisonError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileComparisonError, FileEvent)
        assert isinstance(self.bytesFileComparisonError, FileError)
        assert isinstance(self.bytesFileComparisonError, FileComparisonError)
        assert isinstance(self.bytesFileComparisonError, BytesFileEvent)
        assert isinstance(self.bytesFileComparisonError, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileComparisonError.set_target_from_file, self.bytesFileComparisonError.set_target_from_instance):
            self.bytesFileComparisonError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.bytesFileComparisonError.targetBytesIsAnalyzed == True
            assert self.bytesFileComparisonError.targetBytesFormat == "png"
            assert self.bytesFileComparisonError.targetBytesIsBinary == True

            checksum = self.bytesFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileComparisonError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileComparisonError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileComparisonError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileComparisonError, attrName, newValue)
            assert getattr(self.bytesFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileComparisonError, attrName, badValue)

            assert getattr(self.bytesFileComparisonError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileComparisonError, attrName)
            assert getattr(self.bytesFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileComparisonError.check_attributes_conformity() == False
            assert self.bytesFileComparisonError.to_dict() == {}
            assert str(self.bytesFileComparisonError) == "class not conform"

            setattr(self.bytesFileComparisonError, f"_{attrName}", goodValue)
            assert self.bytesFileComparisonError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileComparisonError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileComparisonError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileComparisonError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileComparisonError.to_dict()
        checksum = self.bytesFileComparisonError.checksum

        assert self.bytesFileComparisonError.update("not_a_dict") == False
        assert self.bytesFileComparisonError.update({"unknownKey": 1}) == False
        assert self.bytesFileComparisonError.from_dict("not_a_dict") == False
        assert self.bytesFileComparisonError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileComparisonError.checksum == checksum

        with mock.patch.object(FileComparisonError, "to_dict", return_value=False):
            assert self.bytesFileComparisonError.to_dict() == {}
        with mock.patch.object(FileComparisonError, "from_dict", return_value=False):
            assert self.bytesFileComparisonError.from_dict(data) == False
        with mock.patch.object(FileComparisonError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileComparisonError.check_attributes_conformity() == False

        self.bytesFileComparisonError.lock()
        assert self.bytesFileComparisonError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileComparisonError.from_dict(data) == False
