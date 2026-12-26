"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileAlreadyExists import *

class Test_bytesLogFileAlreadyExists_u(unittest.TestCase):
    """
        testing class of the BytesLogFileAlreadyExists

            attribute:
                bytesLogFileAlreadyExists: class to test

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
        self.bytesLogFileAlreadyExists = BytesLogFileAlreadyExists(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileOperationError",
            event="bytes log file already exists",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileAlreadyExists",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileAlreadyExists",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAlreadyExistsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileAlreadyExists)
        assert isinstance(self.bytesLogFileAlreadyExists, FileOperationError)
        assert isinstance(self.bytesLogFileAlreadyExists, FileOperationEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileError)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, ClassError)
        assert isinstance(self.bytesLogFileAlreadyExists, ClassEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, Error)
        assert isinstance(self.bytesLogFileAlreadyExists, Event)
        assert isinstance(self.bytesLogFileAlreadyExists, MainClass)
        assert isinstance(self.bytesLogFileAlreadyExists, Exception)

        assert self.bytesLogFileAlreadyExists.id == 1
        assert self.bytesLogFileAlreadyExists.targetFilePath == "data/report.log"
        assert self.bytesLogFileAlreadyExists.fileAction == "read"
        assert self.bytesLogFileAlreadyExists.targetId == 42
        assert self.bytesLogFileAlreadyExists.eventType == "bytesLogFileOperationError"
        assert self.bytesLogFileAlreadyExists.event == "bytes log file already exists"
        assert self.bytesLogFileAlreadyExists.eventCode == 409
        assert self.bytesLogFileAlreadyExists.classType == "BytesLogFileAlreadyExists"
        assert self.bytesLogFileAlreadyExists.className == "BytesLogFileAlreadyExists"
        assert self.bytesLogFileAlreadyExists.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileAlreadyExists(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileOperationError"
        assert defaultErr.event == "bytes log file already exists"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileAlreadyExists"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileAlreadyExists):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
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
            BytesLogFileAlreadyExists(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileAlreadyExists.to_dict()
        createdError = BytesLogFileAlreadyExists.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "bytesLogFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAlreadyExists.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileAlreadyExists.to_json()
        createdError = BytesLogFileAlreadyExists.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAlreadyExists.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileAlreadyExists.to_bytes()
        createdError = BytesLogFileAlreadyExists.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileAlreadyExists)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAlreadyExists.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileAlreadyExists.set_target_from_file, self.bytesLogFileAlreadyExists.set_target_from_instance):
            self.bytesLogFileAlreadyExists.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAlreadyExists.targetId == 55
            assert self.bytesLogFileAlreadyExists.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAlreadyExists.targetClassName == "CustomFile"
            assert self.bytesLogFileAlreadyExists.targetClassId == 12
            assert self.bytesLogFileAlreadyExists.targetClassCode == 0x120
            assert self.bytesLogFileAlreadyExists.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileAlreadyExists.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAlreadyExists.targetFileName == sourceFile.fileName
            assert self.bytesLogFileAlreadyExists.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileAlreadyExists.lock()
        assert self.bytesLogFileAlreadyExists.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileAlreadyExists.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileAlreadyExists.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileAlreadyExists(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileAlreadyExists.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileAlreadyExists.targetFileSize == 88
        assert self.bytesLogFileAlreadyExists.targetFilePath == "data/updated.log"
        assert self.bytesLogFileAlreadyExists.targetFileName == "updated.log"
        assert self.bytesLogFileAlreadyExists.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileAlreadyExists.targetId == 43
        assert self.bytesLogFileAlreadyExists.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileAlreadyExists(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="bytes log file already exists_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAlreadyExists_identity",
            description="instance of bytes log file already exists error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAlreadyExists_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file already exists error_identity",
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
                BytesLogFileAlreadyExists.__init_from_dict__(instance.to_dict()),
                BytesLogFileAlreadyExists.__init_from_json__(instance.to_json()),
                BytesLogFileAlreadyExists.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileAlreadyExists, FileEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, FileError)
        assert isinstance(self.bytesLogFileAlreadyExists, FileOperationEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, FileOperationError)
        assert isinstance(self.bytesLogFileAlreadyExists, FileAlreadyExists)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesFileEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesFileError)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesFileOperationError)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesFileAlreadyExists)
        assert isinstance(self.bytesLogFileAlreadyExists, LogFileEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, LogFileError)
        assert isinstance(self.bytesLogFileAlreadyExists, LogFileOperationError)
        assert isinstance(self.bytesLogFileAlreadyExists, LogFileAlreadyExists)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileError)
        assert isinstance(self.bytesLogFileAlreadyExists, BytesLogFileOperationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAlreadyExists.set_target_from_file, self.bytesLogFileAlreadyExists.set_target_from_instance):
            self.bytesLogFileAlreadyExists.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAlreadyExists.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAlreadyExists.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAlreadyExists.targetBytesIsAnalyzed == True
            assert self.bytesLogFileAlreadyExists.targetBytesFormat == "png"
            assert self.bytesLogFileAlreadyExists.targetBytesIsBinary == True

            checksum = self.bytesLogFileAlreadyExists.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAlreadyExists.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileAlreadyExists()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileAlreadyExists, attrName, newValue)
            assert getattr(self.bytesLogFileAlreadyExists, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAlreadyExists, attrName, badValue)

            assert getattr(self.bytesLogFileAlreadyExists, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileAlreadyExists, attrName)
            assert getattr(self.bytesLogFileAlreadyExists, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAlreadyExists, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAlreadyExists, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAlreadyExists.check_attributes_conformity() == False
            assert self.bytesLogFileAlreadyExists.to_dict() == {}
            assert str(self.bytesLogFileAlreadyExists) == "class not conform"

            setattr(self.bytesLogFileAlreadyExists, f"_{attrName}", goodValue)
            assert self.bytesLogFileAlreadyExists.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileAlreadyExists.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileAlreadyExists.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileAlreadyExists(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAlreadyExists
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAlreadyExists.set_target_from_file, self.bytesLogFileAlreadyExists.set_target_from_instance):
            self.bytesLogFileAlreadyExists.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAlreadyExists.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAlreadyExists.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAlreadyExists.targetLogIsValid == True
            assert self.bytesLogFileAlreadyExists.targetLogEntryCount == 2
            assert self.bytesLogFileAlreadyExists.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileAlreadyExists.targetLogIsValid == False
            assert self.bytesLogFileAlreadyExists.targetLogEntryCount == 2
            assert self.bytesLogFileAlreadyExists.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileAlreadyExists.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAlreadyExists.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileAlreadyExists()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAlreadyExists(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileAlreadyExists, attrName, newValue)
            assert getattr(self.bytesLogFileAlreadyExists, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAlreadyExists, attrName, badValue)

            assert getattr(self.bytesLogFileAlreadyExists, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileAlreadyExists, attrName)
            assert getattr(self.bytesLogFileAlreadyExists, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAlreadyExists, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAlreadyExists, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAlreadyExists.check_attributes_conformity() == False
            assert self.bytesLogFileAlreadyExists.to_dict() == {}
            assert str(self.bytesLogFileAlreadyExists) == "class not conform"

            setattr(self.bytesLogFileAlreadyExists, f"_{attrName}", goodValue)
            assert self.bytesLogFileAlreadyExists.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileAlreadyExists.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileAlreadyExists.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileAlreadyExists(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAlreadyExists
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileAlreadyExists.to_dict()
        checksum = self.bytesLogFileAlreadyExists.checksum

        assert self.bytesLogFileAlreadyExists.update("not_a_dict") == False
        assert self.bytesLogFileAlreadyExists.update({"unknownKey": 1}) == False
        assert self.bytesLogFileAlreadyExists.from_dict("not_a_dict") == False
        assert self.bytesLogFileAlreadyExists.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAlreadyExists.checksum == checksum

        with mock.patch.object(BytesFileAlreadyExists, "to_dict", return_value=False):
            assert self.bytesLogFileAlreadyExists.to_dict() == {}
        with mock.patch.object(BytesFileAlreadyExists, "from_dict", return_value=False):
            assert self.bytesLogFileAlreadyExists.from_dict(data) == False
        with mock.patch.object(BytesFileAlreadyExists, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileAlreadyExists.check_attributes_conformity() == False

        self.bytesLogFileAlreadyExists.lock()
        assert self.bytesLogFileAlreadyExists.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAlreadyExists.from_dict(data) == False