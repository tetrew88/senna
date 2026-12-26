"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedCopyBytesFile import *

class Test_failedCopyBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedCopyBytesFile

            attribute:
                failedCopyBytesFile: class to test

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
        self.failedCopyBytesFile = FailedCopyBytesFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="copy",
            destinationPath="data/archive/report.bin",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileManipulationError",
            event="failed copy bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCopyBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCopyBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCopyFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCopyBytesFile, FailedCopyBytesFile)
        assert isinstance(self.failedCopyBytesFile, FileManipulationError)
        assert isinstance(self.failedCopyBytesFile, FileManipulationEvent)
        assert isinstance(self.failedCopyBytesFile, FileOperationError)
        assert isinstance(self.failedCopyBytesFile, FileOperationEvent)
        assert isinstance(self.failedCopyBytesFile, BytesFileError)
        assert isinstance(self.failedCopyBytesFile, BytesFileEvent)
        assert isinstance(self.failedCopyBytesFile, ClassError)
        assert isinstance(self.failedCopyBytesFile, ClassEvent)
        assert isinstance(self.failedCopyBytesFile, Error)
        assert isinstance(self.failedCopyBytesFile, Event)
        assert isinstance(self.failedCopyBytesFile, MainClass)
        assert isinstance(self.failedCopyBytesFile, Exception)

        assert self.failedCopyBytesFile.id == 1
        assert self.failedCopyBytesFile.targetFilePath == "data/report.bin"
        assert self.failedCopyBytesFile.fileAction == "copy"
        assert self.failedCopyBytesFile.destinationPath == "data/archive/report.bin"
        assert self.failedCopyBytesFile.targetId == 42
        assert self.failedCopyBytesFile.eventType == "bytesFileManipulationError"
        assert self.failedCopyBytesFile.event == "failed copy bytes file"
        assert self.failedCopyBytesFile.eventCode == 500
        assert self.failedCopyBytesFile.classType == "FailedCopyBytesFile"
        assert self.failedCopyBytesFile.className == "FailedCopyBytesFile"
        assert self.failedCopyBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCopyBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "copy"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileManipulationError"
        assert defaultErr.event == "failed copy bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCopyBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCopyBytesFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedCopyBytesFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedCopyBytesFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedCopyBytesFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedCopyBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCopyBytesFile.to_dict()
        createdError = FailedCopyBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCopyBytesFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.fileAction == "copy"
        assert createdError.destinationPath == "data/archive/report.bin"
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCopyBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCopyBytesFile.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCopyBytesFile.to_json()
        createdError = FailedCopyBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCopyBytesFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCopyBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCopyBytesFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCopyBytesFile.to_bytes()
        createdError = FailedCopyBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCopyBytesFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCopyBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCopyBytesFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCopyBytesFile.set_target_from_file, self.failedCopyBytesFile.set_target_from_instance):
            self.failedCopyBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCopyBytesFile.targetId == 55
            assert self.failedCopyBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyBytesFile.targetClassName == "CustomFile"
            assert self.failedCopyBytesFile.targetClassId == 12
            assert self.failedCopyBytesFile.targetClassCode == 0x120
            assert self.failedCopyBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedCopyBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyBytesFile.targetFileName == sourceFile.fileName
            assert self.failedCopyBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedCopyBytesFile.lock()
        assert self.failedCopyBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedCopyBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCopyBytesFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCopyBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCopyBytesFile.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCopyBytesFile.targetFileSize == 88
        assert self.failedCopyBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedCopyBytesFile.targetFileName == "updated.bin"
        assert self.failedCopyBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCopyBytesFile.targetId == 43
        assert self.failedCopyBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCopyBytesFile(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="failed copy file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCopyFile_identity",
            description="instance of failed copy bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCopyFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed copy bytes file error_identity",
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
                FailedCopyBytesFile.__init_from_dict__(instance.to_dict()),
                FailedCopyBytesFile.__init_from_json__(instance.to_json()),
                FailedCopyBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCopyBytesFile, FileEvent)
        assert isinstance(self.failedCopyBytesFile, FileError)
        assert isinstance(self.failedCopyBytesFile, FileOperationEvent)
        assert isinstance(self.failedCopyBytesFile, FileOperationError)
        assert isinstance(self.failedCopyBytesFile, FileManipulationEvent)
        assert isinstance(self.failedCopyBytesFile, FileManipulationError)
        assert isinstance(self.failedCopyBytesFile, FailedCopyFile)
        assert isinstance(self.failedCopyBytesFile, BytesFileEvent)
        assert isinstance(self.failedCopyBytesFile, BytesFileError)
        assert isinstance(self.failedCopyBytesFile, BytesFileOperationError)
        assert isinstance(self.failedCopyBytesFile, BytesFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCopyBytesFile.set_target_from_file, self.failedCopyBytesFile.set_target_from_instance):
            self.failedCopyBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCopyBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyBytesFile.targetBytesIsAnalyzed == True
            assert self.failedCopyBytesFile.targetBytesFormat == "png"
            assert self.failedCopyBytesFile.targetBytesIsBinary == True

            checksum = self.failedCopyBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCopyBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCopyBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCopyBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCopyBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCopyBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCopyBytesFile, attrName, newValue)
            assert getattr(self.failedCopyBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCopyBytesFile, attrName, badValue)

            assert getattr(self.failedCopyBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCopyBytesFile, attrName)
            assert getattr(self.failedCopyBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCopyBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedCopyBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedCopyBytesFile.check_attributes_conformity() == False
            assert self.failedCopyBytesFile.to_dict() == {}
            assert str(self.failedCopyBytesFile) == "class not conform"

            setattr(self.failedCopyBytesFile, f"_{attrName}", goodValue)
            assert self.failedCopyBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCopyBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCopyBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCopyBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCopyBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCopyBytesFile.to_dict()
        checksum = self.failedCopyBytesFile.checksum

        assert self.failedCopyBytesFile.update("not_a_dict") == False
        assert self.failedCopyBytesFile.update({"unknownKey": 1}) == False
        assert self.failedCopyBytesFile.from_dict("not_a_dict") == False
        assert self.failedCopyBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCopyBytesFile.checksum == checksum

        with mock.patch.object(FailedCopyFile, "to_dict", return_value=False):
            assert self.failedCopyBytesFile.to_dict() == {}
        with mock.patch.object(FailedCopyFile, "from_dict", return_value=False):
            assert self.failedCopyBytesFile.from_dict(data) == False
        with mock.patch.object(FailedCopyFile, "check_attributes_conformity", return_value=False):
            assert self.failedCopyBytesFile.check_attributes_conformity() == False

        self.failedCopyBytesFile.lock()
        assert self.failedCopyBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCopyBytesFile.from_dict(data) == False
