"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedMoveBytesFile import *

class Test_failedMoveBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedMoveBytesFile

            attribute:
                failedMoveBytesFile: class to test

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
        self.failedMoveBytesFile = FailedMoveBytesFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="move",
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
            event="failed move bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedMoveBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedMoveBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedMoveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedMoveBytesFile, FailedMoveBytesFile)
        assert isinstance(self.failedMoveBytesFile, FileManipulationError)
        assert isinstance(self.failedMoveBytesFile, FileManipulationEvent)
        assert isinstance(self.failedMoveBytesFile, FileOperationError)
        assert isinstance(self.failedMoveBytesFile, FileOperationEvent)
        assert isinstance(self.failedMoveBytesFile, BytesFileError)
        assert isinstance(self.failedMoveBytesFile, BytesFileEvent)
        assert isinstance(self.failedMoveBytesFile, ClassError)
        assert isinstance(self.failedMoveBytesFile, ClassEvent)
        assert isinstance(self.failedMoveBytesFile, Error)
        assert isinstance(self.failedMoveBytesFile, Event)
        assert isinstance(self.failedMoveBytesFile, MainClass)
        assert isinstance(self.failedMoveBytesFile, Exception)

        assert self.failedMoveBytesFile.id == 1
        assert self.failedMoveBytesFile.targetFilePath == "data/report.bin"
        assert self.failedMoveBytesFile.fileAction == "move"
        assert self.failedMoveBytesFile.destinationPath == "data/archive/report.bin"
        assert self.failedMoveBytesFile.targetId == 42
        assert self.failedMoveBytesFile.eventType == "bytesFileManipulationError"
        assert self.failedMoveBytesFile.event == "failed move bytes file"
        assert self.failedMoveBytesFile.eventCode == 500
        assert self.failedMoveBytesFile.classType == "FailedMoveBytesFile"
        assert self.failedMoveBytesFile.className == "FailedMoveBytesFile"
        assert self.failedMoveBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedMoveBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "move"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileManipulationError"
        assert defaultErr.event == "failed move bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedMoveBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedMoveBytesFile):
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
            FailedMoveBytesFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedMoveBytesFile.to_dict()
        createdError = FailedMoveBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedMoveBytesFile)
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
        assert createdError.fileAction == "move"
        assert createdError.destinationPath == "data/archive/report.bin"
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedMoveBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesFile.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedMoveBytesFile.to_json()
        createdError = FailedMoveBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedMoveBytesFile)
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
            FailedMoveBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedMoveBytesFile.to_bytes()
        createdError = FailedMoveBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedMoveBytesFile)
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
            FailedMoveBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedMoveBytesFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedMoveBytesFile.set_target_from_file, self.failedMoveBytesFile.set_target_from_instance):
            self.failedMoveBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedMoveBytesFile.targetId == 55
            assert self.failedMoveBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveBytesFile.targetClassName == "CustomFile"
            assert self.failedMoveBytesFile.targetClassId == 12
            assert self.failedMoveBytesFile.targetClassCode == 0x120
            assert self.failedMoveBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedMoveBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveBytesFile.targetFileName == sourceFile.fileName
            assert self.failedMoveBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedMoveBytesFile.lock()
        assert self.failedMoveBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedMoveBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedMoveBytesFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedMoveBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedMoveBytesFile.update({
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
        assert self.failedMoveBytesFile.targetFileSize == 88
        assert self.failedMoveBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedMoveBytesFile.targetFileName == "updated.bin"
        assert self.failedMoveBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedMoveBytesFile.targetId == 43
        assert self.failedMoveBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedMoveBytesFile(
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
            event="failed move file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedMoveFile_identity",
            description="instance of failed move bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedMoveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed move bytes file error_identity",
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
                FailedMoveBytesFile.__init_from_dict__(instance.to_dict()),
                FailedMoveBytesFile.__init_from_json__(instance.to_json()),
                FailedMoveBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedMoveBytesFile, FileEvent)
        assert isinstance(self.failedMoveBytesFile, FileError)
        assert isinstance(self.failedMoveBytesFile, FileOperationEvent)
        assert isinstance(self.failedMoveBytesFile, FileOperationError)
        assert isinstance(self.failedMoveBytesFile, FileManipulationEvent)
        assert isinstance(self.failedMoveBytesFile, FileManipulationError)
        assert isinstance(self.failedMoveBytesFile, FailedMoveFile)
        assert isinstance(self.failedMoveBytesFile, BytesFileEvent)
        assert isinstance(self.failedMoveBytesFile, BytesFileError)
        assert isinstance(self.failedMoveBytesFile, BytesFileOperationError)
        assert isinstance(self.failedMoveBytesFile, BytesFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedMoveBytesFile.set_target_from_file, self.failedMoveBytesFile.set_target_from_instance):
            self.failedMoveBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedMoveBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveBytesFile.targetBytesIsAnalyzed == True
            assert self.failedMoveBytesFile.targetBytesFormat == "png"
            assert self.failedMoveBytesFile.targetBytesIsBinary == True

            checksum = self.failedMoveBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedMoveBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedMoveBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedMoveBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedMoveBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedMoveBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedMoveBytesFile, attrName, newValue)
            assert getattr(self.failedMoveBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedMoveBytesFile, attrName, badValue)

            assert getattr(self.failedMoveBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedMoveBytesFile, attrName)
            assert getattr(self.failedMoveBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedMoveBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedMoveBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedMoveBytesFile.check_attributes_conformity() == False
            assert self.failedMoveBytesFile.to_dict() == {}
            assert str(self.failedMoveBytesFile) == "class not conform"

            setattr(self.failedMoveBytesFile, f"_{attrName}", goodValue)
            assert self.failedMoveBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedMoveBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedMoveBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedMoveBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedMoveBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedMoveBytesFile.to_dict()
        checksum = self.failedMoveBytesFile.checksum

        assert self.failedMoveBytesFile.update("not_a_dict") == False
        assert self.failedMoveBytesFile.update({"unknownKey": 1}) == False
        assert self.failedMoveBytesFile.from_dict("not_a_dict") == False
        assert self.failedMoveBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedMoveBytesFile.checksum == checksum

        with mock.patch.object(FailedMoveFile, "to_dict", return_value=False):
            assert self.failedMoveBytesFile.to_dict() == {}
        with mock.patch.object(FailedMoveFile, "from_dict", return_value=False):
            assert self.failedMoveBytesFile.from_dict(data) == False
        with mock.patch.object(FailedMoveFile, "check_attributes_conformity", return_value=False):
            assert self.failedMoveBytesFile.check_attributes_conformity() == False

        self.failedMoveBytesFile.lock()
        assert self.failedMoveBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedMoveBytesFile.from_dict(data) == False
