"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedUnregisterBytesLogFile import *

class Test_failedUnregisterBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterBytesLogFile

            attribute:
                failedUnregisterBytesLogFile: class to test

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
        self.failedUnregisterBytesLogFile = FailedUnregisterBytesLogFile(
            id=1,
            storageName="core_registry",
            storageAction="unregister",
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
            event="failed unregister bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnregisterBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnregisterBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnregisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterBytesLogFile, FailedUnregisterBytesLogFile)
        assert isinstance(self.failedUnregisterBytesLogFile, FileStorageError)
        assert isinstance(self.failedUnregisterBytesLogFile, ClassStorageError)
        assert isinstance(self.failedUnregisterBytesLogFile, ClassStorageEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, ClassError)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, ClassEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, Error)
        assert isinstance(self.failedUnregisterBytesLogFile, Event)
        assert isinstance(self.failedUnregisterBytesLogFile, MainClass)
        assert isinstance(self.failedUnregisterBytesLogFile, Exception)

        assert self.failedUnregisterBytesLogFile.id == 1
        assert self.failedUnregisterBytesLogFile.storageName == "core_registry"
        assert self.failedUnregisterBytesLogFile.storageAction == "unregister"
        assert self.failedUnregisterBytesLogFile.targetId == 42
        assert self.failedUnregisterBytesLogFile.eventType == "bytesLogFileStorageError"
        assert self.failedUnregisterBytesLogFile.event == "failed unregister bytes log file"
        assert self.failedUnregisterBytesLogFile.eventCode == 500
        assert self.failedUnregisterBytesLogFile.classType == "FailedUnregisterBytesLogFile"
        assert self.failedUnregisterBytesLogFile.className == "FailedUnregisterBytesLogFile"
        assert self.failedUnregisterBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnregisterBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "unregister"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStorageError"
        assert defaultErr.event == "failed unregister bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnregisterBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnregisterBytesLogFile):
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
            FailedUnregisterBytesLogFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterBytesLogFile.to_dict()
        createdError = FailedUnregisterBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnregisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "unregister"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesLogFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnregisterBytesLogFile.to_json()
        createdError = FailedUnregisterBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnregisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesLogFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnregisterBytesLogFile.to_bytes()
        createdError = FailedUnregisterBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnregisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesLogFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUnregisterBytesLogFile.set_target_from_file, self.failedUnregisterBytesLogFile.set_target_from_instance):
            self.failedUnregisterBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterBytesLogFile.targetId == 55
            assert self.failedUnregisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterBytesLogFile.targetClassName == "CustomFile"
            assert self.failedUnregisterBytesLogFile.targetClassId == 12
            assert self.failedUnregisterBytesLogFile.targetClassCode == 0x120
            assert self.failedUnregisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedUnregisterBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedUnregisterBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUnregisterBytesLogFile.targetId == 55
            assert self.failedUnregisterBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedUnregisterBytesLogFile.lock()
        assert self.failedUnregisterBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedUnregisterBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUnregisterBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUnregisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUnregisterBytesLogFile.update({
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
        assert self.failedUnregisterBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedUnregisterBytesLogFile.targetFileName == "updated.log"
        assert self.failedUnregisterBytesLogFile.targetFileSize == 88
        assert self.failedUnregisterBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUnregisterBytesLogFile.targetId == 43
        assert self.failedUnregisterBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUnregisterBytesLogFile(
            storageName="_identity",
            storageAction="unregister_identity",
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
            event="failed unregister file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUnregisterFile_identity",
            description="instance of failed unregister bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUnregisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed unregister bytes log file error_identity",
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
                FailedUnregisterBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedUnregisterBytesLogFile.__init_from_json__(instance.to_json()),
                FailedUnregisterBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUnregisterBytesLogFile, FileEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, FileError)
        assert isinstance(self.failedUnregisterBytesLogFile, FileStorageError)
        assert isinstance(self.failedUnregisterBytesLogFile, FailedUnregisterFile)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesFileError)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesFileStorageError)
        assert isinstance(self.failedUnregisterBytesLogFile, FailedUnregisterBytesFile)
        assert isinstance(self.failedUnregisterBytesLogFile, LogFileEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, LogFileError)
        assert isinstance(self.failedUnregisterBytesLogFile, LogFileStorageError)
        assert isinstance(self.failedUnregisterBytesLogFile, FailedUnregisterLogFile)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedUnregisterBytesLogFile, BytesLogFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUnregisterBytesLogFile.set_target_from_file, self.failedUnregisterBytesLogFile.set_target_from_instance):
            self.failedUnregisterBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedUnregisterBytesLogFile.targetBytesFormat == "png"
            assert self.failedUnregisterBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedUnregisterBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnregisterBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUnregisterBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUnregisterBytesLogFile, attrName, newValue)
            assert getattr(self.failedUnregisterBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterBytesLogFile, attrName, badValue)

            assert getattr(self.failedUnregisterBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUnregisterBytesLogFile, attrName)
            assert getattr(self.failedUnregisterBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnregisterBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnregisterBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnregisterBytesLogFile.check_attributes_conformity() == False
            assert self.failedUnregisterBytesLogFile.to_dict() == {}
            assert str(self.failedUnregisterBytesLogFile) == "class not conform"

            setattr(self.failedUnregisterBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedUnregisterBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUnregisterBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUnregisterBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUnregisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnregisterBytesLogFile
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

        for setTarget in (self.failedUnregisterBytesLogFile.set_target_from_file, self.failedUnregisterBytesLogFile.set_target_from_instance):
            self.failedUnregisterBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterBytesLogFile.targetLogIsValid == True
            assert self.failedUnregisterBytesLogFile.targetLogEntryCount == 2
            assert self.failedUnregisterBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUnregisterBytesLogFile.targetLogIsValid == False
            assert self.failedUnregisterBytesLogFile.targetLogEntryCount == 2
            assert self.failedUnregisterBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedUnregisterBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnregisterBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUnregisterBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUnregisterBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUnregisterBytesLogFile, attrName, newValue)
            assert getattr(self.failedUnregisterBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterBytesLogFile, attrName, badValue)

            assert getattr(self.failedUnregisterBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUnregisterBytesLogFile, attrName)
            assert getattr(self.failedUnregisterBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnregisterBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnregisterBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnregisterBytesLogFile.check_attributes_conformity() == False
            assert self.failedUnregisterBytesLogFile.to_dict() == {}
            assert str(self.failedUnregisterBytesLogFile) == "class not conform"

            setattr(self.failedUnregisterBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedUnregisterBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUnregisterBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUnregisterBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUnregisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnregisterBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUnregisterBytesLogFile.to_dict()
        checksum = self.failedUnregisterBytesLogFile.checksum

        assert self.failedUnregisterBytesLogFile.update("not_a_dict") == False
        assert self.failedUnregisterBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedUnregisterBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedUnregisterBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUnregisterBytesLogFile.checksum == checksum

        with mock.patch.object(FailedUnregisterBytesFile, "to_dict", return_value=False):
            assert self.failedUnregisterBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedUnregisterBytesFile, "from_dict", return_value=False):
            assert self.failedUnregisterBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedUnregisterBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedUnregisterBytesLogFile.check_attributes_conformity() == False

        self.failedUnregisterBytesLogFile.lock()
        assert self.failedUnregisterBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedUnregisterBytesLogFile.from_dict(data) == False