"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedSaveBytesLogFile import *

class Test_failedSaveBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedSaveBytesLogFile

            attribute:
                failedSaveBytesLogFile: class to test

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
        self.failedSaveBytesLogFile = FailedSaveBytesLogFile(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            eventType="bytesLogFileStorageError",
            event="failed save bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSaveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSaveBytesLogFile, FailedSaveBytesLogFile)
        assert isinstance(self.failedSaveBytesLogFile, FileStorageError)
        assert isinstance(self.failedSaveBytesLogFile, ClassStorageError)
        assert isinstance(self.failedSaveBytesLogFile, ClassStorageEvent)
        assert isinstance(self.failedSaveBytesLogFile, ClassError)
        assert isinstance(self.failedSaveBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedSaveBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedSaveBytesLogFile, ClassEvent)
        assert isinstance(self.failedSaveBytesLogFile, Error)
        assert isinstance(self.failedSaveBytesLogFile, Event)
        assert isinstance(self.failedSaveBytesLogFile, MainClass)
        assert isinstance(self.failedSaveBytesLogFile, Exception)

        assert self.failedSaveBytesLogFile.id == 1
        assert self.failedSaveBytesLogFile.storageName == "local_sqlite"
        assert self.failedSaveBytesLogFile.storageAction == "save"
        assert self.failedSaveBytesLogFile.targetId == 42
        assert self.failedSaveBytesLogFile.eventType == "bytesLogFileStorageError"
        assert self.failedSaveBytesLogFile.event == "failed save bytes log file"
        assert self.failedSaveBytesLogFile.eventCode == 500
        assert self.failedSaveBytesLogFile.classType == "FailedSaveBytesLogFile"
        assert self.failedSaveBytesLogFile.className == "FailedSaveBytesLogFile"
        assert self.failedSaveBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStorageError"
        assert defaultErr.event == "failed save bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveBytesLogFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedSaveBytesLogFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveBytesLogFile.to_dict()
        createdError = FailedSaveBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesLogFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveBytesLogFile.to_json()
        createdError = FailedSaveBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesLogFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveBytesLogFile.to_bytes()
        createdError = FailedSaveBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesLogFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedSaveBytesLogFile.set_target_from_file, self.failedSaveBytesLogFile.set_target_from_instance):
            self.failedSaveBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesLogFile.targetId == 55
            assert self.failedSaveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesLogFile.targetClassName == "CustomFile"
            assert self.failedSaveBytesLogFile.targetClassId == 12
            assert self.failedSaveBytesLogFile.targetClassCode == 0x120
            assert self.failedSaveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedSaveBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedSaveBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSaveBytesLogFile.targetId == 55
            assert self.failedSaveBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedSaveBytesLogFile.lock()
        assert self.failedSaveBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedSaveBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSaveBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSaveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSaveBytesLogFile.update({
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
        assert self.failedSaveBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedSaveBytesLogFile.targetFileName == "updated.log"
        assert self.failedSaveBytesLogFile.targetFileSize == 88
        assert self.failedSaveBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSaveBytesLogFile.targetId == 43
        assert self.failedSaveBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSaveBytesLogFile(
            storageName="_identity",
            storageAction="save_identity",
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
            eventType="fileStorageError_identity",
            event="failed save file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSaveFile_identity",
            description="instance of failed save bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSaveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed save bytes log file error_identity",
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
                FailedSaveBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedSaveBytesLogFile.__init_from_json__(instance.to_json()),
                FailedSaveBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedSaveBytesLogFile, FileEvent)
        assert isinstance(self.failedSaveBytesLogFile, FileError)
        assert isinstance(self.failedSaveBytesLogFile, FileStorageError)
        assert isinstance(self.failedSaveBytesLogFile, FailedSaveFile)
        assert isinstance(self.failedSaveBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedSaveBytesLogFile, BytesFileError)
        assert isinstance(self.failedSaveBytesLogFile, BytesFileStorageError)
        assert isinstance(self.failedSaveBytesLogFile, FailedSaveBytesFile)
        assert isinstance(self.failedSaveBytesLogFile, LogFileEvent)
        assert isinstance(self.failedSaveBytesLogFile, LogFileError)
        assert isinstance(self.failedSaveBytesLogFile, LogFileStorageError)
        assert isinstance(self.failedSaveBytesLogFile, FailedSaveLogFile)
        assert isinstance(self.failedSaveBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedSaveBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedSaveBytesLogFile, BytesLogFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedSaveBytesLogFile.set_target_from_file, self.failedSaveBytesLogFile.set_target_from_instance):
            self.failedSaveBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedSaveBytesLogFile.targetBytesFormat == "png"
            assert self.failedSaveBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedSaveBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedSaveBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedSaveBytesLogFile, attrName, newValue)
            assert getattr(self.failedSaveBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveBytesLogFile, attrName, badValue)

            assert getattr(self.failedSaveBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedSaveBytesLogFile, attrName)
            assert getattr(self.failedSaveBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveBytesLogFile.check_attributes_conformity() == False
            assert self.failedSaveBytesLogFile.to_dict() == {}
            assert str(self.failedSaveBytesLogFile) == "class not conform"

            setattr(self.failedSaveBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedSaveBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedSaveBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedSaveBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedSaveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveBytesLogFile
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

        for setTarget in (self.failedSaveBytesLogFile.set_target_from_file, self.failedSaveBytesLogFile.set_target_from_instance):
            self.failedSaveBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesLogFile.targetLogIsValid == True
            assert self.failedSaveBytesLogFile.targetLogEntryCount == 2
            assert self.failedSaveBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedSaveBytesLogFile.targetLogIsValid == False
            assert self.failedSaveBytesLogFile.targetLogEntryCount == 2
            assert self.failedSaveBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedSaveBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedSaveBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedSaveBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedSaveBytesLogFile, attrName, newValue)
            assert getattr(self.failedSaveBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveBytesLogFile, attrName, badValue)

            assert getattr(self.failedSaveBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedSaveBytesLogFile, attrName)
            assert getattr(self.failedSaveBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveBytesLogFile.check_attributes_conformity() == False
            assert self.failedSaveBytesLogFile.to_dict() == {}
            assert str(self.failedSaveBytesLogFile) == "class not conform"

            setattr(self.failedSaveBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedSaveBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedSaveBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedSaveBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedSaveBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedSaveBytesLogFile.to_dict()
        checksum = self.failedSaveBytesLogFile.checksum

        assert self.failedSaveBytesLogFile.update("not_a_dict") == False
        assert self.failedSaveBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedSaveBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedSaveBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedSaveBytesLogFile.checksum == checksum

        with mock.patch.object(FailedSaveBytesFile, "to_dict", return_value=False):
            assert self.failedSaveBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedSaveBytesFile, "from_dict", return_value=False):
            assert self.failedSaveBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedSaveBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedSaveBytesLogFile.check_attributes_conformity() == False

        self.failedSaveBytesLogFile.lock()
        assert self.failedSaveBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedSaveBytesLogFile.from_dict(data) == False