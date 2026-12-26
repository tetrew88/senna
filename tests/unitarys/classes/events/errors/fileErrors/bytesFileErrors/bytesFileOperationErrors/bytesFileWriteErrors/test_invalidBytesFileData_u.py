"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.invalidBytesFileData import *

class Test_invalidBytesFileData_u(unittest.TestCase):
    """
        testing class of the InvalidBytesFileData

            attribute:
                invalidBytesFileData: class to test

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
        self.invalidBytesFileData = InvalidBytesFileData(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileWriteError",
            event="invalid bytes file data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidBytesFileData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidBytesFileData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidBytesFileData, InvalidBytesFileData)
        assert isinstance(self.invalidBytesFileData, BytesFileWriteError)
        assert isinstance(self.invalidBytesFileData, FileWriteEvent)
        assert isinstance(self.invalidBytesFileData, FileOperationError)
        assert isinstance(self.invalidBytesFileData, FileOperationEvent)
        assert isinstance(self.invalidBytesFileData, BytesFileError)
        assert isinstance(self.invalidBytesFileData, BytesFileEvent)
        assert isinstance(self.invalidBytesFileData, ClassError)
        assert isinstance(self.invalidBytesFileData, ClassEvent)
        assert isinstance(self.invalidBytesFileData, Error)
        assert isinstance(self.invalidBytesFileData, Event)
        assert isinstance(self.invalidBytesFileData, MainClass)
        assert isinstance(self.invalidBytesFileData, Exception)

        assert self.invalidBytesFileData.id == 1
        assert self.invalidBytesFileData.targetFilePath == "data/report.bin"
        assert self.invalidBytesFileData.fileAction == "write"
        assert self.invalidBytesFileData.targetId == 42
        assert self.invalidBytesFileData.eventType == "bytesFileWriteError"
        assert self.invalidBytesFileData.event == "invalid bytes file data"
        assert self.invalidBytesFileData.eventCode == 422
        assert self.invalidBytesFileData.classType == "InvalidBytesFileData"
        assert self.invalidBytesFileData.className == "InvalidBytesFileData"
        assert self.invalidBytesFileData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidBytesFileData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileWriteError"
        assert defaultErr.event == "invalid bytes file data"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidBytesFileData"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidBytesFileData):
            raise defaultErr
        with self.assertRaises(BytesFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            InvalidBytesFileData(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidBytesFileData(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidBytesFileData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidBytesFileData.to_dict()
        createdError = InvalidBytesFileData.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidBytesFileData)
        assert isinstance(createdError, BytesFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "bytesFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesFileData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidBytesFileData.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidBytesFileData.to_json()
        createdError = InvalidBytesFileData.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidBytesFileData)
        assert isinstance(createdError, BytesFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesFileData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidBytesFileData.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidBytesFileData.to_bytes()
        createdError = InvalidBytesFileData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidBytesFileData)
        assert isinstance(createdError, BytesFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesFileData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidBytesFileData.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidBytesFileData.set_target_from_file, self.invalidBytesFileData.set_target_from_instance):
            self.invalidBytesFileData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesFileData.targetId == 55
            assert self.invalidBytesFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesFileData.targetClassName == "CustomFile"
            assert self.invalidBytesFileData.targetClassId == 12
            assert self.invalidBytesFileData.targetClassCode == 0x120
            assert self.invalidBytesFileData.targetFileSize == sourceFile.fileSize
            assert self.invalidBytesFileData.targetFilePath == sourceFile.filePath
            assert self.invalidBytesFileData.targetFileName == sourceFile.fileName
            assert self.invalidBytesFileData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidBytesFileData.lock()
        assert self.invalidBytesFileData.set_target_from_file(sourceFile) == False
        assert self.invalidBytesFileData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidBytesFileData.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidBytesFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidBytesFileData.update({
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
        assert self.invalidBytesFileData.targetFileSize == 88
        assert self.invalidBytesFileData.targetFilePath == "data/updated.bin"
        assert self.invalidBytesFileData.targetFileName == "updated.bin"
        assert self.invalidBytesFileData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidBytesFileData.targetId == 43
        assert self.invalidBytesFileData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesFileData(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of invalid bytes file data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid bytes file data error_identity",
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
                InvalidBytesFileData.__init_from_dict__(instance.to_dict()),
                InvalidBytesFileData.__init_from_json__(instance.to_json()),
                InvalidBytesFileData.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidBytesFileData, FileEvent)
        assert isinstance(self.invalidBytesFileData, FileError)
        assert isinstance(self.invalidBytesFileData, FileOperationEvent)
        assert isinstance(self.invalidBytesFileData, FileOperationError)
        assert isinstance(self.invalidBytesFileData, FileWriteEvent)
        assert isinstance(self.invalidBytesFileData, FileWriteError)
        assert isinstance(self.invalidBytesFileData, BytesFileEvent)
        assert isinstance(self.invalidBytesFileData, BytesFileError)
        assert isinstance(self.invalidBytesFileData, BytesFileOperationError)
        assert isinstance(self.invalidBytesFileData, BytesFileWriteError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidBytesFileData.set_target_from_file, self.invalidBytesFileData.set_target_from_instance):
            self.invalidBytesFileData.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesFileData.targetFilePath == sourceFile.filePath
            assert self.invalidBytesFileData.targetBytesIsAnalyzed == True
            assert self.invalidBytesFileData.targetBytesFormat == "png"
            assert self.invalidBytesFileData.targetBytesIsBinary == True

            checksum = self.invalidBytesFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesFileData.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = InvalidBytesFileData()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            InvalidBytesFileData(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesFileData(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesFileData(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesFileData, attrName, newValue)
            assert getattr(self.invalidBytesFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesFileData, attrName, badValue)

            assert getattr(self.invalidBytesFileData, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesFileData, attrName)
            assert getattr(self.invalidBytesFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesFileData.check_attributes_conformity() == False
            assert self.invalidBytesFileData.to_dict() == {}
            assert str(self.invalidBytesFileData) == "class not conform"

            setattr(self.invalidBytesFileData, f"_{attrName}", goodValue)
            assert self.invalidBytesFileData.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.invalidBytesFileData.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.invalidBytesFileData.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = InvalidBytesFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesFileData
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)
