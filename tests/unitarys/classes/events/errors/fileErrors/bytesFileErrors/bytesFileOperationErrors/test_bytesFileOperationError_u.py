"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileOperationError import *

class Test_bytesFileOperationError_u(unittest.TestCase):
    """
        testing class of the BytesFileOperationError

            attribute:
                bytesFileOperationError: class to test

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
        self.bytesFileOperationError = BytesFileOperationError(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileOperationError",
            event="bytes file operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileOperationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileOperationError, BytesFileOperationError)
        assert isinstance(self.bytesFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesFileOperationError, BytesFileError)
        assert isinstance(self.bytesFileOperationError, BytesFileEvent)
        assert isinstance(self.bytesFileOperationError, ClassError)
        assert isinstance(self.bytesFileOperationError, ClassEvent)
        assert isinstance(self.bytesFileOperationError, Error)
        assert isinstance(self.bytesFileOperationError, Event)
        assert isinstance(self.bytesFileOperationError, MainClass)
        assert isinstance(self.bytesFileOperationError, Exception)

        assert self.bytesFileOperationError.id == 1
        assert self.bytesFileOperationError.targetFilePath == "data/report.bin"
        assert self.bytesFileOperationError.fileAction == "read"
        assert self.bytesFileOperationError.targetId == 42
        assert self.bytesFileOperationError.eventType == "bytesFileOperationError"
        assert self.bytesFileOperationError.event == "bytes file operation error"
        assert self.bytesFileOperationError.eventCode == 500
        assert self.bytesFileOperationError.classType == "BytesFileOperationError"
        assert self.bytesFileOperationError.className == "BytesFileOperationError"
        assert self.bytesFileOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileOperationError"
        assert defaultErr.event == "bytes file operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "BytesFileOperationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileOperationError):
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
            BytesFileOperationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileOperationError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileOperationError.to_dict()
        createdError = BytesFileOperationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "bytesFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileOperationError.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileOperationError.to_json()
        createdError = BytesFileOperationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileOperationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileOperationError.to_bytes()
        createdError = BytesFileOperationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileOperationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileOperationError.set_target_from_file, self.bytesFileOperationError.set_target_from_instance):
            self.bytesFileOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileOperationError.targetId == 55
            assert self.bytesFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileOperationError.targetClassName == "CustomFile"
            assert self.bytesFileOperationError.targetClassId == 12
            assert self.bytesFileOperationError.targetClassCode == 0x120
            assert self.bytesFileOperationError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileOperationError.targetFileName == sourceFile.fileName
            assert self.bytesFileOperationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileOperationError.lock()
        assert self.bytesFileOperationError.set_target_from_file(sourceFile) == False
        assert self.bytesFileOperationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileOperationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileOperationError.update({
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
        assert self.bytesFileOperationError.targetFileSize == 88
        assert self.bytesFileOperationError.targetFilePath == "data/updated.bin"
        assert self.bytesFileOperationError.targetFileName == "updated.bin"
        assert self.bytesFileOperationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileOperationError.targetId == 43
        assert self.bytesFileOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileOperationError(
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
            eventType="fileOperationError_identity",
            event="bytes file operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileOperationError_identity",
            description="instance of bytes file operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file operation error_identity",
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
                BytesFileOperationError.__init_from_dict__(instance.to_dict()),
                BytesFileOperationError.__init_from_json__(instance.to_json()),
                BytesFileOperationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileOperationError, FileEvent)
        assert isinstance(self.bytesFileOperationError, FileError)
        assert isinstance(self.bytesFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesFileOperationError, FileOperationError)
        assert isinstance(self.bytesFileOperationError, BytesFileEvent)
        assert isinstance(self.bytesFileOperationError, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileOperationError.set_target_from_file, self.bytesFileOperationError.set_target_from_instance):
            self.bytesFileOperationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileOperationError.targetBytesIsAnalyzed == True
            assert self.bytesFileOperationError.targetBytesFormat == "png"
            assert self.bytesFileOperationError.targetBytesIsBinary == True

            checksum = self.bytesFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileOperationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileOperationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileOperationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileOperationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileOperationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileOperationError, attrName, newValue)
            assert getattr(self.bytesFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileOperationError, attrName, badValue)

            assert getattr(self.bytesFileOperationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileOperationError, attrName)
            assert getattr(self.bytesFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileOperationError.check_attributes_conformity() == False
            assert self.bytesFileOperationError.to_dict() == {}
            assert str(self.bytesFileOperationError) == "class not conform"

            setattr(self.bytesFileOperationError, f"_{attrName}", goodValue)
            assert self.bytesFileOperationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileOperationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileOperationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileOperationError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileOperationError.to_dict()
        checksum = self.bytesFileOperationError.checksum

        assert self.bytesFileOperationError.update("not_a_dict") == False
        assert self.bytesFileOperationError.update({"unknownKey": 1}) == False
        assert self.bytesFileOperationError.from_dict("not_a_dict") == False
        assert self.bytesFileOperationError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileOperationError.checksum == checksum

        with mock.patch.object(FileOperationError, "to_dict", return_value=False):
            assert self.bytesFileOperationError.to_dict() == {}
        with mock.patch.object(FileOperationError, "from_dict", return_value=False):
            assert self.bytesFileOperationError.from_dict(data) == False
        with mock.patch.object(FileOperationError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileOperationError.check_attributes_conformity() == False

        self.bytesFileOperationError.lock()
        assert self.bytesFileOperationError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileOperationError.from_dict(data) == False
