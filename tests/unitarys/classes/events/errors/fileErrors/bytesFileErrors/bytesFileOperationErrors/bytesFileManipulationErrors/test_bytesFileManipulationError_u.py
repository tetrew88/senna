"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.bytesFileManipulationError import *

class Test_bytesFileManipulationError_u(unittest.TestCase):
    """
        testing class of the BytesFileManipulationError

            attribute:
                bytesFileManipulationError: class to test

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
        self.bytesFileManipulationError = BytesFileManipulationError(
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
            event="bytes file manipulation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileManipulationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileManipulationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileManipulationError, BytesFileManipulationError)
        assert isinstance(self.bytesFileManipulationError, FileManipulationEvent)
        assert isinstance(self.bytesFileManipulationError, FileOperationError)
        assert isinstance(self.bytesFileManipulationError, FileOperationEvent)
        assert isinstance(self.bytesFileManipulationError, BytesFileError)
        assert isinstance(self.bytesFileManipulationError, BytesFileEvent)
        assert isinstance(self.bytesFileManipulationError, ClassError)
        assert isinstance(self.bytesFileManipulationError, ClassEvent)
        assert isinstance(self.bytesFileManipulationError, Error)
        assert isinstance(self.bytesFileManipulationError, Event)
        assert isinstance(self.bytesFileManipulationError, MainClass)
        assert isinstance(self.bytesFileManipulationError, Exception)

        assert self.bytesFileManipulationError.id == 1
        assert self.bytesFileManipulationError.targetFilePath == "data/report.bin"
        assert self.bytesFileManipulationError.fileAction == "move"
        assert self.bytesFileManipulationError.destinationPath == "data/archive/report.bin"
        assert self.bytesFileManipulationError.targetId == 42
        assert self.bytesFileManipulationError.eventType == "bytesFileManipulationError"
        assert self.bytesFileManipulationError.event == "bytes file manipulation error"
        assert self.bytesFileManipulationError.eventCode == 500
        assert self.bytesFileManipulationError.classType == "BytesFileManipulationError"
        assert self.bytesFileManipulationError.className == "BytesFileManipulationError"
        assert self.bytesFileManipulationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileManipulationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileManipulationError"
        assert defaultErr.event == "bytes file manipulation error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileManipulationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileManipulationError):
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
            BytesFileManipulationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationError(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileManipulationError.to_dict()
        createdError = BytesFileManipulationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileManipulationError)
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
            BytesFileManipulationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationError.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileManipulationError.to_json()
        createdError = BytesFileManipulationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileManipulationError)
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
            BytesFileManipulationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileManipulationError.to_bytes()
        createdError = BytesFileManipulationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileManipulationError)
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
            BytesFileManipulationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileManipulationError.set_target_from_file, self.bytesFileManipulationError.set_target_from_instance):
            self.bytesFileManipulationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileManipulationError.targetId == 55
            assert self.bytesFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileManipulationError.targetClassName == "CustomFile"
            assert self.bytesFileManipulationError.targetClassId == 12
            assert self.bytesFileManipulationError.targetClassCode == 0x120
            assert self.bytesFileManipulationError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileManipulationError.targetFileName == sourceFile.fileName
            assert self.bytesFileManipulationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileManipulationError.lock()
        assert self.bytesFileManipulationError.set_target_from_file(sourceFile) == False
        assert self.bytesFileManipulationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileManipulationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileManipulationError.update({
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
        assert self.bytesFileManipulationError.targetFileSize == 88
        assert self.bytesFileManipulationError.targetFilePath == "data/updated.bin"
        assert self.bytesFileManipulationError.targetFileName == "updated.bin"
        assert self.bytesFileManipulationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileManipulationError.targetId == 43
        assert self.bytesFileManipulationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileManipulationError(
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
            event="bytes file manipulation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileManipulationError_identity",
            description="instance of bytes file manipulation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file manipulation error_identity",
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
                BytesFileManipulationError.__init_from_dict__(instance.to_dict()),
                BytesFileManipulationError.__init_from_json__(instance.to_json()),
                BytesFileManipulationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileManipulationError, FileEvent)
        assert isinstance(self.bytesFileManipulationError, FileError)
        assert isinstance(self.bytesFileManipulationError, FileOperationEvent)
        assert isinstance(self.bytesFileManipulationError, FileOperationError)
        assert isinstance(self.bytesFileManipulationError, FileManipulationEvent)
        assert isinstance(self.bytesFileManipulationError, FileManipulationError)
        assert isinstance(self.bytesFileManipulationError, BytesFileEvent)
        assert isinstance(self.bytesFileManipulationError, BytesFileError)
        assert isinstance(self.bytesFileManipulationError, BytesFileOperationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileManipulationError.set_target_from_file, self.bytesFileManipulationError.set_target_from_instance):
            self.bytesFileManipulationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileManipulationError.targetBytesIsAnalyzed == True
            assert self.bytesFileManipulationError.targetBytesFormat == "png"
            assert self.bytesFileManipulationError.targetBytesIsBinary == True

            checksum = self.bytesFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileManipulationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileManipulationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileManipulationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileManipulationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileManipulationError, attrName, newValue)
            assert getattr(self.bytesFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileManipulationError, attrName, badValue)

            assert getattr(self.bytesFileManipulationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileManipulationError, attrName)
            assert getattr(self.bytesFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileManipulationError.check_attributes_conformity() == False
            assert self.bytesFileManipulationError.to_dict() == {}
            assert str(self.bytesFileManipulationError) == "class not conform"

            setattr(self.bytesFileManipulationError, f"_{attrName}", goodValue)
            assert self.bytesFileManipulationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileManipulationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileManipulationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileManipulationError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileManipulationError.to_dict()
        checksum = self.bytesFileManipulationError.checksum

        assert self.bytesFileManipulationError.update("not_a_dict") == False
        assert self.bytesFileManipulationError.update({"unknownKey": 1}) == False
        assert self.bytesFileManipulationError.from_dict("not_a_dict") == False
        assert self.bytesFileManipulationError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileManipulationError.checksum == checksum

        with mock.patch.object(FileManipulationError, "to_dict", return_value=False):
            assert self.bytesFileManipulationError.to_dict() == {}
        with mock.patch.object(FileManipulationError, "from_dict", return_value=False):
            assert self.bytesFileManipulationError.from_dict(data) == False
        with mock.patch.object(FileManipulationError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileManipulationError.check_attributes_conformity() == False

        self.bytesFileManipulationError.lock()
        assert self.bytesFileManipulationError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileManipulationError.from_dict(data) == False
