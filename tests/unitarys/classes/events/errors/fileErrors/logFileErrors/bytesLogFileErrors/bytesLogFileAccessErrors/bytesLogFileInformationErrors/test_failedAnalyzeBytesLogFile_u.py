"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedAnalyzeBytesLogFile import *

class Test_failedAnalyzeBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesLogFile

            attribute:
                failedAnalyzeBytesLogFile: class to test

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
        self.failedAnalyzeBytesLogFile = FailedAnalyzeBytesLogFile(
            id=1,
            accessorName="testAccessor",
            accessType="analyze",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileInformationError",
            event="failed analyze bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAnalyzeBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAnalyzeBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileSizeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAnalyzeBytesLogFile, FailedAnalyzeBytesLogFile)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileInformationError)
        assert isinstance(self.failedAnalyzeBytesLogFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, ClassAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, ClassAccessEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, ClassError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, ClassEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, Error)
        assert isinstance(self.failedAnalyzeBytesLogFile, Event)
        assert isinstance(self.failedAnalyzeBytesLogFile, MainClass)
        assert isinstance(self.failedAnalyzeBytesLogFile, Exception)

        assert self.failedAnalyzeBytesLogFile.id == 1
        assert self.failedAnalyzeBytesLogFile.accessorName == "testAccessor"
        assert self.failedAnalyzeBytesLogFile.accessType == "analyze"
        assert self.failedAnalyzeBytesLogFile.targetId == 42
        assert self.failedAnalyzeBytesLogFile.eventType == "bytesLogFileInformationError"
        assert self.failedAnalyzeBytesLogFile.event == "failed analyze bytes log file"
        assert self.failedAnalyzeBytesLogFile.eventCode == 500
        assert self.failedAnalyzeBytesLogFile.classType == "FailedAnalyzeBytesLogFile"
        assert self.failedAnalyzeBytesLogFile.className == "FailedAnalyzeBytesLogFile"
        assert self.failedAnalyzeBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAnalyzeBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "analyze"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileInformationError"
        assert defaultErr.event == "failed analyze bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAnalyzeBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAnalyzeBytesLogFile):
            raise defaultErr
        with self.assertRaises(BytesLogFileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAnalyzeBytesLogFile.to_dict()
        createdError = FailedAnalyzeBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAnalyzeBytesLogFile)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "analyze"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesLogFile.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAnalyzeBytesLogFile.to_json()
        createdError = FailedAnalyzeBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAnalyzeBytesLogFile)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesLogFile.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAnalyzeBytesLogFile.to_bytes()
        createdError = FailedAnalyzeBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAnalyzeBytesLogFile)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesLogFile.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAnalyzeBytesLogFile.set_target_from_file, self.failedAnalyzeBytesLogFile.set_target_from_instance):
            self.failedAnalyzeBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesLogFile.targetId == 55
            assert self.failedAnalyzeBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesLogFile.targetClassName == "CustomFile"
            assert self.failedAnalyzeBytesLogFile.targetClassId == 12
            assert self.failedAnalyzeBytesLogFile.targetClassCode == 0x120
            assert self.failedAnalyzeBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedAnalyzeBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedAnalyzeBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAnalyzeBytesLogFile.targetId == 55
            assert self.failedAnalyzeBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedAnalyzeBytesLogFile.lock()
        assert self.failedAnalyzeBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedAnalyzeBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAnalyzeBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAnalyzeBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAnalyzeBytesLogFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedAnalyzeBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedAnalyzeBytesLogFile.targetFileName == "updated.log"
        assert self.failedAnalyzeBytesLogFile.targetFileSize == 88
        assert self.failedAnalyzeBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAnalyzeBytesLogFile.targetId == 43
        assert self.failedAnalyzeBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAnalyzeBytesLogFile(
            accessorName="_identity",
            accessType="get_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileInformationError_identity",
            event="failed analyze bytes log file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileSize_identity",
            description="instance of failed analyze bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileSize_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed analyze bytes log file error_identity",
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
                FailedAnalyzeBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedAnalyzeBytesLogFile.__init_from_json__(instance.to_json()),
                FailedAnalyzeBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAnalyzeBytesLogFile, FileEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, FileError)
        assert isinstance(self.failedAnalyzeBytesLogFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, FileInformationError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesFileError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesFileAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesFileInformationError)
        assert isinstance(self.failedAnalyzeBytesLogFile, FailedAnalyzeBytesFile)
        assert isinstance(self.failedAnalyzeBytesLogFile, LogFileEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, LogFileError)
        assert isinstance(self.failedAnalyzeBytesLogFile, LogFileAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, LogFileInformationError)
        assert isinstance(self.failedAnalyzeBytesLogFile, FailedAnalyzeLogFile)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileAccessError)
        assert isinstance(self.failedAnalyzeBytesLogFile, BytesLogFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedAnalyzeBytesLogFile.set_target_from_file, self.failedAnalyzeBytesLogFile.set_target_from_instance):
            self.failedAnalyzeBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedAnalyzeBytesLogFile.targetBytesFormat == "png"
            assert self.failedAnalyzeBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedAnalyzeBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedAnalyzeBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedAnalyzeBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedAnalyzeBytesLogFile, attrName, newValue)
            assert getattr(self.failedAnalyzeBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAnalyzeBytesLogFile, attrName, badValue)

            assert getattr(self.failedAnalyzeBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAnalyzeBytesLogFile, attrName)
            assert getattr(self.failedAnalyzeBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedAnalyzeBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedAnalyzeBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedAnalyzeBytesLogFile.check_attributes_conformity() == False
            assert self.failedAnalyzeBytesLogFile.to_dict() == {}
            assert str(self.failedAnalyzeBytesLogFile) == "class not conform"

            setattr(self.failedAnalyzeBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedAnalyzeBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedAnalyzeBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedAnalyzeBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedAnalyzeBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAnalyzeBytesLogFile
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

        for setTarget in (self.failedAnalyzeBytesLogFile.set_target_from_file, self.failedAnalyzeBytesLogFile.set_target_from_instance):
            self.failedAnalyzeBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesLogFile.targetLogIsValid == True
            assert self.failedAnalyzeBytesLogFile.targetLogEntryCount == 2
            assert self.failedAnalyzeBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedAnalyzeBytesLogFile.targetLogIsValid == False
            assert self.failedAnalyzeBytesLogFile.targetLogEntryCount == 2
            assert self.failedAnalyzeBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedAnalyzeBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedAnalyzeBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedAnalyzeBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedAnalyzeBytesLogFile, attrName, newValue)
            assert getattr(self.failedAnalyzeBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAnalyzeBytesLogFile, attrName, badValue)

            assert getattr(self.failedAnalyzeBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedAnalyzeBytesLogFile, attrName)
            assert getattr(self.failedAnalyzeBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedAnalyzeBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedAnalyzeBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedAnalyzeBytesLogFile.check_attributes_conformity() == False
            assert self.failedAnalyzeBytesLogFile.to_dict() == {}
            assert str(self.failedAnalyzeBytesLogFile) == "class not conform"

            setattr(self.failedAnalyzeBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedAnalyzeBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedAnalyzeBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedAnalyzeBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedAnalyzeBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAnalyzeBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedAnalyzeBytesLogFile.to_dict()
        checksum = self.failedAnalyzeBytesLogFile.checksum

        assert self.failedAnalyzeBytesLogFile.update("not_a_dict") == False
        assert self.failedAnalyzeBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedAnalyzeBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedAnalyzeBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedAnalyzeBytesLogFile.checksum == checksum

        with mock.patch.object(FailedAnalyzeBytesFile, "to_dict", return_value=False):
            assert self.failedAnalyzeBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedAnalyzeBytesFile, "from_dict", return_value=False):
            assert self.failedAnalyzeBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedAnalyzeBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedAnalyzeBytesLogFile.check_attributes_conformity() == False

        self.failedAnalyzeBytesLogFile.lock()
        assert self.failedAnalyzeBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedAnalyzeBytesLogFile.from_dict(data) == False