"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileOperationError import *

class Test_bytesLogFileOperationError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileOperationError

            attribute:
                bytesLogFileOperationError: class to test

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
        self.bytesLogFileOperationError = BytesLogFileOperationError(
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
            event="bytes log file operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileOperationError",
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
        assert isinstance(self.bytesLogFileOperationError, BytesLogFileOperationError)
        assert isinstance(self.bytesLogFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesLogFileOperationError, BytesLogFileError)
        assert isinstance(self.bytesLogFileOperationError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileOperationError, ClassError)
        assert isinstance(self.bytesLogFileOperationError, ClassEvent)
        assert isinstance(self.bytesLogFileOperationError, Error)
        assert isinstance(self.bytesLogFileOperationError, Event)
        assert isinstance(self.bytesLogFileOperationError, MainClass)
        assert isinstance(self.bytesLogFileOperationError, Exception)

        assert self.bytesLogFileOperationError.id == 1
        assert self.bytesLogFileOperationError.targetFilePath == "data/report.log"
        assert self.bytesLogFileOperationError.fileAction == "read"
        assert self.bytesLogFileOperationError.targetId == 42
        assert self.bytesLogFileOperationError.eventType == "bytesLogFileOperationError"
        assert self.bytesLogFileOperationError.event == "bytes log file operation error"
        assert self.bytesLogFileOperationError.eventCode == 500
        assert self.bytesLogFileOperationError.classType == "BytesLogFileOperationError"
        assert self.bytesLogFileOperationError.className == "BytesLogFileOperationError"
        assert self.bytesLogFileOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileOperationError"
        assert defaultErr.event == "bytes log file operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "BytesLogFileOperationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileOperationError):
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
            BytesLogFileOperationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileOperationError.to_dict()
        createdError = BytesLogFileOperationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileOperationError)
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
            BytesLogFileOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationError.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileOperationError.to_json()
        createdError = BytesLogFileOperationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileOperationError)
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
            BytesLogFileOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileOperationError.to_bytes()
        createdError = BytesLogFileOperationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileOperationError)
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
            BytesLogFileOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileOperationError.set_target_from_file, self.bytesLogFileOperationError.set_target_from_instance):
            self.bytesLogFileOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationError.targetId == 55
            assert self.bytesLogFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationError.targetClassName == "CustomFile"
            assert self.bytesLogFileOperationError.targetClassId == 12
            assert self.bytesLogFileOperationError.targetClassCode == 0x120
            assert self.bytesLogFileOperationError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileOperationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileOperationError.lock()
        assert self.bytesLogFileOperationError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileOperationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileOperationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileOperationError.update({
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
        assert self.bytesLogFileOperationError.targetFileSize == 88
        assert self.bytesLogFileOperationError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileOperationError.targetFileName == "updated.log"
        assert self.bytesLogFileOperationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileOperationError.targetId == 43
        assert self.bytesLogFileOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileOperationError(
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
            event="bytes log file operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileOperationError_identity",
            description="instance of bytes log file operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file operation error_identity",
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
                BytesLogFileOperationError.__init_from_dict__(instance.to_dict()),
                BytesLogFileOperationError.__init_from_json__(instance.to_json()),
                BytesLogFileOperationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileOperationError, FileEvent)
        assert isinstance(self.bytesLogFileOperationError, FileError)
        assert isinstance(self.bytesLogFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesLogFileOperationError, FileOperationError)
        assert isinstance(self.bytesLogFileOperationError, BytesFileEvent)
        assert isinstance(self.bytesLogFileOperationError, BytesFileError)
        assert isinstance(self.bytesLogFileOperationError, BytesFileOperationError)
        assert isinstance(self.bytesLogFileOperationError, LogFileEvent)
        assert isinstance(self.bytesLogFileOperationError, LogFileError)
        assert isinstance(self.bytesLogFileOperationError, LogFileOperationError)
        assert isinstance(self.bytesLogFileOperationError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileOperationError, BytesLogFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileOperationError.set_target_from_file, self.bytesLogFileOperationError.set_target_from_instance):
            self.bytesLogFileOperationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileOperationError.targetBytesFormat == "png"
            assert self.bytesLogFileOperationError.targetBytesIsBinary == True

            checksum = self.bytesLogFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileOperationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileOperationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileOperationError, attrName, newValue)
            assert getattr(self.bytesLogFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileOperationError, attrName, badValue)

            assert getattr(self.bytesLogFileOperationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileOperationError, attrName)
            assert getattr(self.bytesLogFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileOperationError.check_attributes_conformity() == False
            assert self.bytesLogFileOperationError.to_dict() == {}
            assert str(self.bytesLogFileOperationError) == "class not conform"

            setattr(self.bytesLogFileOperationError, f"_{attrName}", goodValue)
            assert self.bytesLogFileOperationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileOperationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileOperationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileOperationError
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

        for setTarget in (self.bytesLogFileOperationError.set_target_from_file, self.bytesLogFileOperationError.set_target_from_instance):
            self.bytesLogFileOperationError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationError.targetLogIsValid == True
            assert self.bytesLogFileOperationError.targetLogEntryCount == 2
            assert self.bytesLogFileOperationError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileOperationError.targetLogIsValid == False
            assert self.bytesLogFileOperationError.targetLogEntryCount == 2
            assert self.bytesLogFileOperationError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileOperationError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileOperationError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileOperationError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileOperationError, attrName, newValue)
            assert getattr(self.bytesLogFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileOperationError, attrName, badValue)

            assert getattr(self.bytesLogFileOperationError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileOperationError, attrName)
            assert getattr(self.bytesLogFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileOperationError.check_attributes_conformity() == False
            assert self.bytesLogFileOperationError.to_dict() == {}
            assert str(self.bytesLogFileOperationError) == "class not conform"

            setattr(self.bytesLogFileOperationError, f"_{attrName}", goodValue)
            assert self.bytesLogFileOperationError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileOperationError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileOperationError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileOperationError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileOperationError.to_dict()
        checksum = self.bytesLogFileOperationError.checksum

        assert self.bytesLogFileOperationError.update("not_a_dict") == False
        assert self.bytesLogFileOperationError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileOperationError.from_dict("not_a_dict") == False
        assert self.bytesLogFileOperationError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileOperationError.checksum == checksum

        with mock.patch.object(BytesFileOperationError, "to_dict", return_value=False):
            assert self.bytesLogFileOperationError.to_dict() == {}
        with mock.patch.object(BytesFileOperationError, "from_dict", return_value=False):
            assert self.bytesLogFileOperationError.from_dict(data) == False
        with mock.patch.object(BytesFileOperationError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileOperationError.check_attributes_conformity() == False

        self.bytesLogFileOperationError.lock()
        assert self.bytesLogFileOperationError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileOperationError.from_dict(data) == False