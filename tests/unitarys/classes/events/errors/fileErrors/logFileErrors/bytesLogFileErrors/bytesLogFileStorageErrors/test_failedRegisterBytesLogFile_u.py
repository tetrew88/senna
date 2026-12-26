"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedRegisterBytesLogFile import *

class Test_failedRegisterBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedRegisterBytesLogFile

            attribute:
                failedRegisterBytesLogFile: class to test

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
        self.failedRegisterBytesLogFile = FailedRegisterBytesLogFile(
            id=1,
            storageName="core_registry",
            storageAction="register",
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
            event="failed register bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterBytesLogFile, FailedRegisterBytesLogFile)
        assert isinstance(self.failedRegisterBytesLogFile, FileStorageError)
        assert isinstance(self.failedRegisterBytesLogFile, ClassStorageError)
        assert isinstance(self.failedRegisterBytesLogFile, ClassStorageEvent)
        assert isinstance(self.failedRegisterBytesLogFile, ClassError)
        assert isinstance(self.failedRegisterBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedRegisterBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedRegisterBytesLogFile, ClassEvent)
        assert isinstance(self.failedRegisterBytesLogFile, Error)
        assert isinstance(self.failedRegisterBytesLogFile, Event)
        assert isinstance(self.failedRegisterBytesLogFile, MainClass)
        assert isinstance(self.failedRegisterBytesLogFile, Exception)

        assert self.failedRegisterBytesLogFile.id == 1
        assert self.failedRegisterBytesLogFile.storageName == "core_registry"
        assert self.failedRegisterBytesLogFile.storageAction == "register"
        assert self.failedRegisterBytesLogFile.targetId == 42
        assert self.failedRegisterBytesLogFile.eventType == "bytesLogFileStorageError"
        assert self.failedRegisterBytesLogFile.event == "failed register bytes log file"
        assert self.failedRegisterBytesLogFile.eventCode == 500
        assert self.failedRegisterBytesLogFile.classType == "FailedRegisterBytesLogFile"
        assert self.failedRegisterBytesLogFile.className == "FailedRegisterBytesLogFile"
        assert self.failedRegisterBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStorageError"
        assert defaultErr.event == "failed register bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterBytesLogFile):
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
            FailedRegisterBytesLogFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterBytesLogFile.to_dict()
        createdError = FailedRegisterBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterBytesLogFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterBytesLogFile.to_json()
        createdError = FailedRegisterBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterBytesLogFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterBytesLogFile.to_bytes()
        createdError = FailedRegisterBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterBytesLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterBytesLogFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRegisterBytesLogFile.set_target_from_file, self.failedRegisterBytesLogFile.set_target_from_instance):
            self.failedRegisterBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterBytesLogFile.targetId == 55
            assert self.failedRegisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterBytesLogFile.targetClassName == "CustomFile"
            assert self.failedRegisterBytesLogFile.targetClassId == 12
            assert self.failedRegisterBytesLogFile.targetClassCode == 0x120
            assert self.failedRegisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedRegisterBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedRegisterBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRegisterBytesLogFile.targetId == 55
            assert self.failedRegisterBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedRegisterBytesLogFile.lock()
        assert self.failedRegisterBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedRegisterBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRegisterBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRegisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRegisterBytesLogFile.update({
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
        assert self.failedRegisterBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedRegisterBytesLogFile.targetFileName == "updated.log"
        assert self.failedRegisterBytesLogFile.targetFileSize == 88
        assert self.failedRegisterBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRegisterBytesLogFile.targetId == 43
        assert self.failedRegisterBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRegisterBytesLogFile(
            storageName="_identity",
            storageAction="register_identity",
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
            event="failed register file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRegisterFile_identity",
            description="instance of failed register bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRegisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed register bytes log file error_identity",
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
                FailedRegisterBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedRegisterBytesLogFile.__init_from_json__(instance.to_json()),
                FailedRegisterBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRegisterBytesLogFile, FileEvent)
        assert isinstance(self.failedRegisterBytesLogFile, FileError)
        assert isinstance(self.failedRegisterBytesLogFile, FileStorageError)
        assert isinstance(self.failedRegisterBytesLogFile, FailedRegisterFile)
        assert isinstance(self.failedRegisterBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedRegisterBytesLogFile, BytesFileError)
        assert isinstance(self.failedRegisterBytesLogFile, BytesFileStorageError)
        assert isinstance(self.failedRegisterBytesLogFile, FailedRegisterBytesFile)
        assert isinstance(self.failedRegisterBytesLogFile, LogFileEvent)
        assert isinstance(self.failedRegisterBytesLogFile, LogFileError)
        assert isinstance(self.failedRegisterBytesLogFile, LogFileStorageError)
        assert isinstance(self.failedRegisterBytesLogFile, FailedRegisterLogFile)
        assert isinstance(self.failedRegisterBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedRegisterBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedRegisterBytesLogFile, BytesLogFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedRegisterBytesLogFile.set_target_from_file, self.failedRegisterBytesLogFile.set_target_from_instance):
            self.failedRegisterBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedRegisterBytesLogFile.targetBytesFormat == "png"
            assert self.failedRegisterBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedRegisterBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRegisterBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedRegisterBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedRegisterBytesLogFile, attrName, newValue)
            assert getattr(self.failedRegisterBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterBytesLogFile, attrName, badValue)

            assert getattr(self.failedRegisterBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRegisterBytesLogFile, attrName)
            assert getattr(self.failedRegisterBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRegisterBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRegisterBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRegisterBytesLogFile.check_attributes_conformity() == False
            assert self.failedRegisterBytesLogFile.to_dict() == {}
            assert str(self.failedRegisterBytesLogFile) == "class not conform"

            setattr(self.failedRegisterBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedRegisterBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedRegisterBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedRegisterBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedRegisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRegisterBytesLogFile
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

        for setTarget in (self.failedRegisterBytesLogFile.set_target_from_file, self.failedRegisterBytesLogFile.set_target_from_instance):
            self.failedRegisterBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterBytesLogFile.targetLogIsValid == True
            assert self.failedRegisterBytesLogFile.targetLogEntryCount == 2
            assert self.failedRegisterBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedRegisterBytesLogFile.targetLogIsValid == False
            assert self.failedRegisterBytesLogFile.targetLogEntryCount == 2
            assert self.failedRegisterBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedRegisterBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRegisterBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedRegisterBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedRegisterBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedRegisterBytesLogFile, attrName, newValue)
            assert getattr(self.failedRegisterBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterBytesLogFile, attrName, badValue)

            assert getattr(self.failedRegisterBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedRegisterBytesLogFile, attrName)
            assert getattr(self.failedRegisterBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRegisterBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedRegisterBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedRegisterBytesLogFile.check_attributes_conformity() == False
            assert self.failedRegisterBytesLogFile.to_dict() == {}
            assert str(self.failedRegisterBytesLogFile) == "class not conform"

            setattr(self.failedRegisterBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedRegisterBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedRegisterBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedRegisterBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedRegisterBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRegisterBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedRegisterBytesLogFile.to_dict()
        checksum = self.failedRegisterBytesLogFile.checksum

        assert self.failedRegisterBytesLogFile.update("not_a_dict") == False
        assert self.failedRegisterBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedRegisterBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedRegisterBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedRegisterBytesLogFile.checksum == checksum

        with mock.patch.object(FailedRegisterBytesFile, "to_dict", return_value=False):
            assert self.failedRegisterBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedRegisterBytesFile, "from_dict", return_value=False):
            assert self.failedRegisterBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedRegisterBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedRegisterBytesLogFile.check_attributes_conformity() == False

        self.failedRegisterBytesLogFile.lock()
        assert self.failedRegisterBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedRegisterBytesLogFile.from_dict(data) == False