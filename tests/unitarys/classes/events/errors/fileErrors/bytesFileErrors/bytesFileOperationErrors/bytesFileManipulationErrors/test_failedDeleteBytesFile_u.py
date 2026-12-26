"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedDeleteBytesFile import *

class Test_failedDeleteBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedDeleteBytesFile

            attribute:
                failedDeleteBytesFile: class to test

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
        self.failedDeleteBytesFile = FailedDeleteBytesFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="delete",
            destinationPath="",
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
            event="failed delete bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeleteBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeleteBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeleteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeleteBytesFile, FailedDeleteBytesFile)
        assert isinstance(self.failedDeleteBytesFile, FileManipulationError)
        assert isinstance(self.failedDeleteBytesFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteBytesFile, FileOperationError)
        assert isinstance(self.failedDeleteBytesFile, FileOperationEvent)
        assert isinstance(self.failedDeleteBytesFile, BytesFileError)
        assert isinstance(self.failedDeleteBytesFile, BytesFileEvent)
        assert isinstance(self.failedDeleteBytesFile, ClassError)
        assert isinstance(self.failedDeleteBytesFile, ClassEvent)
        assert isinstance(self.failedDeleteBytesFile, Error)
        assert isinstance(self.failedDeleteBytesFile, Event)
        assert isinstance(self.failedDeleteBytesFile, MainClass)
        assert isinstance(self.failedDeleteBytesFile, Exception)

        assert self.failedDeleteBytesFile.id == 1
        assert self.failedDeleteBytesFile.targetFilePath == "data/report.bin"
        assert self.failedDeleteBytesFile.fileAction == "delete"
        assert self.failedDeleteBytesFile.destinationPath == ""
        assert self.failedDeleteBytesFile.targetId == 42
        assert self.failedDeleteBytesFile.eventType == "bytesFileManipulationError"
        assert self.failedDeleteBytesFile.event == "failed delete bytes file"
        assert self.failedDeleteBytesFile.eventCode == 500
        assert self.failedDeleteBytesFile.classType == "FailedDeleteBytesFile"
        assert self.failedDeleteBytesFile.className == "FailedDeleteBytesFile"
        assert self.failedDeleteBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeleteBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "delete"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileManipulationError"
        assert defaultErr.event == "failed delete bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeleteBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeleteBytesFile):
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
            FailedDeleteBytesFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeleteBytesFile.to_dict()
        createdError = FailedDeleteBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeleteBytesFile)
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
        assert createdError.fileAction == "delete"
        assert createdError.destinationPath == ""
        assert createdError.eventType == "bytesFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeleteBytesFile.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeleteBytesFile.to_json()
        createdError = FailedDeleteBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeleteBytesFile)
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
            FailedDeleteBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeleteBytesFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeleteBytesFile.to_bytes()
        createdError = FailedDeleteBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeleteBytesFile)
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
            FailedDeleteBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeleteBytesFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeleteBytesFile.set_target_from_file, self.failedDeleteBytesFile.set_target_from_instance):
            self.failedDeleteBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteBytesFile.targetId == 55
            assert self.failedDeleteBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteBytesFile.targetClassName == "CustomFile"
            assert self.failedDeleteBytesFile.targetClassId == 12
            assert self.failedDeleteBytesFile.targetClassCode == 0x120
            assert self.failedDeleteBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeleteBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteBytesFile.targetFileName == sourceFile.fileName
            assert self.failedDeleteBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedDeleteBytesFile.lock()
        assert self.failedDeleteBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedDeleteBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeleteBytesFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeleteBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeleteBytesFile.update({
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
        assert self.failedDeleteBytesFile.targetFileSize == 88
        assert self.failedDeleteBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedDeleteBytesFile.targetFileName == "updated.bin"
        assert self.failedDeleteBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeleteBytesFile.targetId == 43
        assert self.failedDeleteBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeleteBytesFile(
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
            event="failed delete file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeleteFile_identity",
            description="instance of failed delete bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeleteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed delete bytes file error_identity",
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
                FailedDeleteBytesFile.__init_from_dict__(instance.to_dict()),
                FailedDeleteBytesFile.__init_from_json__(instance.to_json()),
                FailedDeleteBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedDeleteBytesFile, FileEvent)
        assert isinstance(self.failedDeleteBytesFile, FileError)
        assert isinstance(self.failedDeleteBytesFile, FileOperationEvent)
        assert isinstance(self.failedDeleteBytesFile, FileOperationError)
        assert isinstance(self.failedDeleteBytesFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteBytesFile, FileManipulationError)
        assert isinstance(self.failedDeleteBytesFile, FailedDeleteFile)
        assert isinstance(self.failedDeleteBytesFile, BytesFileEvent)
        assert isinstance(self.failedDeleteBytesFile, BytesFileError)
        assert isinstance(self.failedDeleteBytesFile, BytesFileOperationError)
        assert isinstance(self.failedDeleteBytesFile, BytesFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeleteBytesFile.set_target_from_file, self.failedDeleteBytesFile.set_target_from_instance):
            self.failedDeleteBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteBytesFile.targetBytesIsAnalyzed == True
            assert self.failedDeleteBytesFile.targetBytesFormat == "png"
            assert self.failedDeleteBytesFile.targetBytesIsBinary == True

            checksum = self.failedDeleteBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeleteBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedDeleteBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedDeleteBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedDeleteBytesFile, attrName, newValue)
            assert getattr(self.failedDeleteBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeleteBytesFile, attrName, badValue)

            assert getattr(self.failedDeleteBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDeleteBytesFile, attrName)
            assert getattr(self.failedDeleteBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeleteBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeleteBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeleteBytesFile.check_attributes_conformity() == False
            assert self.failedDeleteBytesFile.to_dict() == {}
            assert str(self.failedDeleteBytesFile) == "class not conform"

            setattr(self.failedDeleteBytesFile, f"_{attrName}", goodValue)
            assert self.failedDeleteBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedDeleteBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedDeleteBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedDeleteBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeleteBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedDeleteBytesFile.to_dict()
        checksum = self.failedDeleteBytesFile.checksum

        assert self.failedDeleteBytesFile.update("not_a_dict") == False
        assert self.failedDeleteBytesFile.update({"unknownKey": 1}) == False
        assert self.failedDeleteBytesFile.from_dict("not_a_dict") == False
        assert self.failedDeleteBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedDeleteBytesFile.checksum == checksum

        with mock.patch.object(FailedDeleteFile, "to_dict", return_value=False):
            assert self.failedDeleteBytesFile.to_dict() == {}
        with mock.patch.object(FailedDeleteFile, "from_dict", return_value=False):
            assert self.failedDeleteBytesFile.from_dict(data) == False
        with mock.patch.object(FailedDeleteFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeleteBytesFile.check_attributes_conformity() == False

        self.failedDeleteBytesFile.lock()
        assert self.failedDeleteBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedDeleteBytesFile.from_dict(data) == False
