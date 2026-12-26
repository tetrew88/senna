"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileNotFound import *

class Test_bytesFileNotFound_u(unittest.TestCase):
    """
        testing class of the BytesFileNotFound

            attribute:
                bytesFileNotFound: class to test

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
        self.bytesFileNotFound = BytesFileNotFound(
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
            event="bytes file not found",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileNotFound",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileNotFound",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotFoundTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileNotFound, BytesFileNotFound)
        assert isinstance(self.bytesFileNotFound, FileOperationError)
        assert isinstance(self.bytesFileNotFound, FileOperationEvent)
        assert isinstance(self.bytesFileNotFound, BytesFileError)
        assert isinstance(self.bytesFileNotFound, BytesFileEvent)
        assert isinstance(self.bytesFileNotFound, ClassError)
        assert isinstance(self.bytesFileNotFound, ClassEvent)
        assert isinstance(self.bytesFileNotFound, Error)
        assert isinstance(self.bytesFileNotFound, Event)
        assert isinstance(self.bytesFileNotFound, MainClass)
        assert isinstance(self.bytesFileNotFound, Exception)

        assert self.bytesFileNotFound.id == 1
        assert self.bytesFileNotFound.targetFilePath == "data/report.bin"
        assert self.bytesFileNotFound.fileAction == "read"
        assert self.bytesFileNotFound.targetId == 42
        assert self.bytesFileNotFound.eventType == "bytesFileOperationError"
        assert self.bytesFileNotFound.event == "bytes file not found"
        assert self.bytesFileNotFound.eventCode == 404
        assert self.bytesFileNotFound.classType == "BytesFileNotFound"
        assert self.bytesFileNotFound.className == "BytesFileNotFound"
        assert self.bytesFileNotFound.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileNotFound(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileOperationError"
        assert defaultErr.event == "bytes file not found"
        assert defaultErr.eventCode == 404
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileNotFound"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileNotFound):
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
            BytesFileNotFound(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileNotFound(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileNotFound(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileNotFound.to_dict()
        createdError = BytesFileNotFound.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileNotFound)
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
        assert createdError.fileAction == "read"
        assert createdError.eventType == "bytesFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileNotFound.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileNotFound.to_json()
        createdError = BytesFileNotFound.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileNotFound)
        assert isinstance(createdError, FileOperationError)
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
            BytesFileNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileNotFound.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileNotFound.to_bytes()
        createdError = BytesFileNotFound.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileNotFound)
        assert isinstance(createdError, FileOperationError)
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
            BytesFileNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileNotFound.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileNotFound.set_target_from_file, self.bytesFileNotFound.set_target_from_instance):
            self.bytesFileNotFound.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileNotFound.targetId == 55
            assert self.bytesFileNotFound.targetClassUuid == sourceFile.uuid
            assert self.bytesFileNotFound.targetClassName == "CustomFile"
            assert self.bytesFileNotFound.targetClassId == 12
            assert self.bytesFileNotFound.targetClassCode == 0x120
            assert self.bytesFileNotFound.targetFileSize == sourceFile.fileSize
            assert self.bytesFileNotFound.targetFilePath == sourceFile.filePath
            assert self.bytesFileNotFound.targetFileName == sourceFile.fileName
            assert self.bytesFileNotFound.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileNotFound.lock()
        assert self.bytesFileNotFound.set_target_from_file(sourceFile) == False
        assert self.bytesFileNotFound.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileNotFound.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileNotFound(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileNotFound.update({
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
        assert self.bytesFileNotFound.targetFileSize == 88
        assert self.bytesFileNotFound.targetFilePath == "data/updated.bin"
        assert self.bytesFileNotFound.targetFileName == "updated.bin"
        assert self.bytesFileNotFound.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileNotFound.targetId == 43
        assert self.bytesFileNotFound.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileNotFound(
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
            event="bytes file not found_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileNotFound_identity",
            description="instance of bytes file not found error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotFound_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file not found error_identity",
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
                BytesFileNotFound.__init_from_dict__(instance.to_dict()),
                BytesFileNotFound.__init_from_json__(instance.to_json()),
                BytesFileNotFound.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileNotFound, FileEvent)
        assert isinstance(self.bytesFileNotFound, FileError)
        assert isinstance(self.bytesFileNotFound, FileOperationEvent)
        assert isinstance(self.bytesFileNotFound, FileOperationError)
        assert isinstance(self.bytesFileNotFound, FileNotFound)
        assert isinstance(self.bytesFileNotFound, BytesFileEvent)
        assert isinstance(self.bytesFileNotFound, BytesFileError)
        assert isinstance(self.bytesFileNotFound, BytesFileOperationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileNotFound.set_target_from_file, self.bytesFileNotFound.set_target_from_instance):
            self.bytesFileNotFound.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileNotFound.targetClassUuid == sourceFile.uuid
            assert self.bytesFileNotFound.targetFilePath == sourceFile.filePath
            assert self.bytesFileNotFound.targetBytesIsAnalyzed == True
            assert self.bytesFileNotFound.targetBytesFormat == "png"
            assert self.bytesFileNotFound.targetBytesIsBinary == True

            checksum = self.bytesFileNotFound.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileNotFound.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileNotFound()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileNotFound(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileNotFound(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileNotFound(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileNotFound, attrName, newValue)
            assert getattr(self.bytesFileNotFound, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileNotFound, attrName, badValue)

            assert getattr(self.bytesFileNotFound, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileNotFound, attrName)
            assert getattr(self.bytesFileNotFound, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileNotFound, f"_{attrName}", badValue)
            assert getattr(self.bytesFileNotFound, f"check_{attrName}_conformity")() == False
            assert self.bytesFileNotFound.check_attributes_conformity() == False
            assert self.bytesFileNotFound.to_dict() == {}
            assert str(self.bytesFileNotFound) == "class not conform"

            setattr(self.bytesFileNotFound, f"_{attrName}", goodValue)
            assert self.bytesFileNotFound.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileNotFound.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileNotFound.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileNotFound(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileNotFound
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileNotFound.to_dict()
        checksum = self.bytesFileNotFound.checksum

        assert self.bytesFileNotFound.update("not_a_dict") == False
        assert self.bytesFileNotFound.update({"unknownKey": 1}) == False
        assert self.bytesFileNotFound.from_dict("not_a_dict") == False
        assert self.bytesFileNotFound.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileNotFound.checksum == checksum

        with mock.patch.object(FileNotFound, "to_dict", return_value=False):
            assert self.bytesFileNotFound.to_dict() == {}
        with mock.patch.object(FileNotFound, "from_dict", return_value=False):
            assert self.bytesFileNotFound.from_dict(data) == False
        with mock.patch.object(FileNotFound, "check_attributes_conformity", return_value=False):
            assert self.bytesFileNotFound.check_attributes_conformity() == False

        self.bytesFileNotFound.lock()
        assert self.bytesFileNotFound.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileNotFound.from_dict(data) == False
