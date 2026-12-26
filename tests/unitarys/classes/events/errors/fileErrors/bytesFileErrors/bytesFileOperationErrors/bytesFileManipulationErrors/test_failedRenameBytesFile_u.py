"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedRenameBytesFile import *

class Test_failedRenameBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedRenameBytesFile

            attribute:
                failedRenameBytesFile: class to test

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
        self.failedRenameBytesFile = FailedRenameBytesFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="rename",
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
            event="failed rename bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRenameBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRenameBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRenameFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRenameBytesFile, FailedRenameBytesFile)
        assert isinstance(self.failedRenameBytesFile, FileManipulationError)
        assert isinstance(self.failedRenameBytesFile, FileManipulationEvent)
        assert isinstance(self.failedRenameBytesFile, FileOperationError)
        assert isinstance(self.failedRenameBytesFile, FileOperationEvent)
        assert isinstance(self.failedRenameBytesFile, BytesFileError)
        assert isinstance(self.failedRenameBytesFile, BytesFileEvent)
        assert isinstance(self.failedRenameBytesFile, ClassError)
        assert isinstance(self.failedRenameBytesFile, ClassEvent)
        assert isinstance(self.failedRenameBytesFile, Error)
        assert isinstance(self.failedRenameBytesFile, Event)
        assert isinstance(self.failedRenameBytesFile, MainClass)
        assert isinstance(self.failedRenameBytesFile, Exception)

        assert self.failedRenameBytesFile.id == 1
        assert self.failedRenameBytesFile.targetFilePath == "data/report.bin"
        assert self.failedRenameBytesFile.fileAction == "rename"
        assert self.failedRenameBytesFile.destinationPath == "data/archive/report.bin"
        assert self.failedRenameBytesFile.targetId == 42
        assert self.failedRenameBytesFile.eventType == "bytesFileManipulationError"
        assert self.failedRenameBytesFile.event == "failed rename bytes file"
        assert self.failedRenameBytesFile.eventCode == 500
        assert self.failedRenameBytesFile.classType == "FailedRenameBytesFile"
        assert self.failedRenameBytesFile.className == "FailedRenameBytesFile"
        assert self.failedRenameBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRenameBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rename"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileManipulationError"
        assert defaultErr.event == "failed rename bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRenameBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRenameBytesFile):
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
            FailedRenameBytesFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRenameBytesFile.to_dict()
        createdError = FailedRenameBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRenameBytesFile)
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
        assert createdError.fileAction == "rename"
        assert createdError.destinationPath == "data/archive/report.bin"
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesFile.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRenameBytesFile.to_json()
        createdError = FailedRenameBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRenameBytesFile)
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
            FailedRenameBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRenameBytesFile.to_bytes()
        createdError = FailedRenameBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRenameBytesFile)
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
            FailedRenameBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRenameBytesFile.set_target_from_file, self.failedRenameBytesFile.set_target_from_instance):
            self.failedRenameBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRenameBytesFile.targetId == 55
            assert self.failedRenameBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameBytesFile.targetClassName == "CustomFile"
            assert self.failedRenameBytesFile.targetClassId == 12
            assert self.failedRenameBytesFile.targetClassCode == 0x120
            assert self.failedRenameBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedRenameBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameBytesFile.targetFileName == sourceFile.fileName
            assert self.failedRenameBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRenameBytesFile.lock()
        assert self.failedRenameBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedRenameBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRenameBytesFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRenameBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRenameBytesFile.update({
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
        assert self.failedRenameBytesFile.targetFileSize == 88
        assert self.failedRenameBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedRenameBytesFile.targetFileName == "updated.bin"
        assert self.failedRenameBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRenameBytesFile.targetId == 43
        assert self.failedRenameBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameBytesFile(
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
            event="failed rename file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFile_identity",
            description="instance of failed rename bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename bytes file error_identity",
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
                FailedRenameBytesFile.__init_from_dict__(instance.to_dict()),
                FailedRenameBytesFile.__init_from_json__(instance.to_json()),
                FailedRenameBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRenameBytesFile, FileEvent)
        assert isinstance(self.failedRenameBytesFile, FileError)
        assert isinstance(self.failedRenameBytesFile, FileOperationEvent)
        assert isinstance(self.failedRenameBytesFile, FileOperationError)
        assert isinstance(self.failedRenameBytesFile, FileManipulationEvent)
        assert isinstance(self.failedRenameBytesFile, FileManipulationError)
        assert isinstance(self.failedRenameBytesFile, FailedRenameFile)
        assert isinstance(self.failedRenameBytesFile, BytesFileEvent)
        assert isinstance(self.failedRenameBytesFile, BytesFileError)
        assert isinstance(self.failedRenameBytesFile, BytesFileOperationError)
        assert isinstance(self.failedRenameBytesFile, BytesFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRenameBytesFile.set_target_from_file, self.failedRenameBytesFile.set_target_from_instance):
            self.failedRenameBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedRenameBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameBytesFile.targetBytesIsAnalyzed == True
            assert self.failedRenameBytesFile.targetBytesFormat == "png"
            assert self.failedRenameBytesFile.targetBytesIsBinary == True

            checksum = self.failedRenameBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedRenameBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedRenameBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedRenameBytesFile, attrName, newValue)
            assert getattr(self.failedRenameBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameBytesFile, attrName, badValue)

            assert getattr(self.failedRenameBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRenameBytesFile, attrName)
            assert getattr(self.failedRenameBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameBytesFile.check_attributes_conformity() == False
            assert self.failedRenameBytesFile.to_dict() == {}
            assert str(self.failedRenameBytesFile) == "class not conform"

            setattr(self.failedRenameBytesFile, f"_{attrName}", goodValue)
            assert self.failedRenameBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedRenameBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedRenameBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedRenameBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedRenameBytesFile.to_dict()
        checksum = self.failedRenameBytesFile.checksum

        assert self.failedRenameBytesFile.update("not_a_dict") == False
        assert self.failedRenameBytesFile.update({"unknownKey": 1}) == False
        assert self.failedRenameBytesFile.from_dict("not_a_dict") == False
        assert self.failedRenameBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedRenameBytesFile.checksum == checksum

        with mock.patch.object(FailedRenameFile, "to_dict", return_value=False):
            assert self.failedRenameBytesFile.to_dict() == {}
        with mock.patch.object(FailedRenameFile, "from_dict", return_value=False):
            assert self.failedRenameBytesFile.from_dict(data) == False
        with mock.patch.object(FailedRenameFile, "check_attributes_conformity", return_value=False):
            assert self.failedRenameBytesFile.check_attributes_conformity() == False

        self.failedRenameBytesFile.lock()
        assert self.failedRenameBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedRenameBytesFile.from_dict(data) == False
