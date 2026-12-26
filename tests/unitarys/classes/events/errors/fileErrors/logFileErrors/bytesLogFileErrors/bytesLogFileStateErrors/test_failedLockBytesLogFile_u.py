"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedLockBytesLogFile import *

class Test_failedLockBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedLockBytesLogFile

            attribute:
                failedLockBytesLogFile: class to test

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
        self.failedLockBytesLogFile = FailedLockBytesLogFile(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="bytesLogFileStateError",
            event="failed lock bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLockFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLockBytesLogFile, FailedLockBytesLogFile)
        assert isinstance(self.failedLockBytesLogFile, FileStateError)
        assert isinstance(self.failedLockBytesLogFile, ClassStateError)
        assert isinstance(self.failedLockBytesLogFile, ClassStateEvent)
        assert isinstance(self.failedLockBytesLogFile, ClassError)
        assert isinstance(self.failedLockBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedLockBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedLockBytesLogFile, ClassEvent)
        assert isinstance(self.failedLockBytesLogFile, Error)
        assert isinstance(self.failedLockBytesLogFile, Event)
        assert isinstance(self.failedLockBytesLogFile, MainClass)
        assert isinstance(self.failedLockBytesLogFile, Exception)

        assert self.failedLockBytesLogFile.id == 1
        assert self.failedLockBytesLogFile.stateName == "readOnly"
        assert self.failedLockBytesLogFile.oldState == "False"
        assert self.failedLockBytesLogFile.newState == "True"
        assert self.failedLockBytesLogFile.targetId == 42
        assert self.failedLockBytesLogFile.eventType == "bytesLogFileStateError"
        assert self.failedLockBytesLogFile.event == "failed lock bytes log file"
        assert self.failedLockBytesLogFile.eventCode == 500
        assert self.failedLockBytesLogFile.classType == "FailedLockBytesLogFile"
        assert self.failedLockBytesLogFile.className == "FailedLockBytesLogFile"
        assert self.failedLockBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "failed lock bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockBytesLogFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedLockBytesLogFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(newState=123)
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockBytesLogFile.to_dict()
        createdError = FailedLockBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesLogFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockBytesLogFile.to_json()
        createdError = FailedLockBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesLogFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockBytesLogFile.to_bytes()
        createdError = FailedLockBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesLogFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLockBytesLogFile.set_target_from_file, self.failedLockBytesLogFile.set_target_from_instance):
            self.failedLockBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesLogFile.targetId == 55
            assert self.failedLockBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesLogFile.targetClassName == "CustomFile"
            assert self.failedLockBytesLogFile.targetClassId == 12
            assert self.failedLockBytesLogFile.targetClassCode == 0x120
            assert self.failedLockBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedLockBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedLockBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLockBytesLogFile.targetId == 55
            assert self.failedLockBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedLockBytesLogFile.lock()
        assert self.failedLockBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedLockBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLockBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLockBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLockBytesLogFile.update({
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
        assert self.failedLockBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedLockBytesLogFile.targetFileName == "updated.log"
        assert self.failedLockBytesLogFile.targetFileSize == 88
        assert self.failedLockBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLockBytesLogFile.targetId == 43
        assert self.failedLockBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLockBytesLogFile(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed lock file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLockFile_identity",
            description="instance of failed lock bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed lock bytes log file error_identity",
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
                FailedLockBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedLockBytesLogFile.__init_from_json__(instance.to_json()),
                FailedLockBytesLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLockBytesLogFile, FileEvent)
        assert isinstance(self.failedLockBytesLogFile, FileError)
        assert isinstance(self.failedLockBytesLogFile, FileStateError)
        assert isinstance(self.failedLockBytesLogFile, FailedLockFile)
        assert isinstance(self.failedLockBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedLockBytesLogFile, BytesFileError)
        assert isinstance(self.failedLockBytesLogFile, BytesFileStateError)
        assert isinstance(self.failedLockBytesLogFile, FailedLockBytesFile)
        assert isinstance(self.failedLockBytesLogFile, LogFileEvent)
        assert isinstance(self.failedLockBytesLogFile, LogFileError)
        assert isinstance(self.failedLockBytesLogFile, LogFileStateError)
        assert isinstance(self.failedLockBytesLogFile, FailedLockLogFile)
        assert isinstance(self.failedLockBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedLockBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedLockBytesLogFile, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedLockBytesLogFile.set_target_from_file, self.failedLockBytesLogFile.set_target_from_instance):
            self.failedLockBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedLockBytesLogFile.targetBytesFormat == "png"
            assert self.failedLockBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedLockBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedLockBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedLockBytesLogFile, attrName, newValue)
            assert getattr(self.failedLockBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockBytesLogFile, attrName, badValue)

            assert getattr(self.failedLockBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLockBytesLogFile, attrName)
            assert getattr(self.failedLockBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockBytesLogFile.check_attributes_conformity() == False
            assert self.failedLockBytesLogFile.to_dict() == {}
            assert str(self.failedLockBytesLogFile) == "class not conform"

            setattr(self.failedLockBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedLockBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedLockBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedLockBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedLockBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockBytesLogFile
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

        for setTarget in (self.failedLockBytesLogFile.set_target_from_file, self.failedLockBytesLogFile.set_target_from_instance):
            self.failedLockBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesLogFile.targetLogIsValid == True
            assert self.failedLockBytesLogFile.targetLogEntryCount == 2
            assert self.failedLockBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedLockBytesLogFile.targetLogIsValid == False
            assert self.failedLockBytesLogFile.targetLogEntryCount == 2
            assert self.failedLockBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedLockBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedLockBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedLockBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedLockBytesLogFile, attrName, newValue)
            assert getattr(self.failedLockBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockBytesLogFile, attrName, badValue)

            assert getattr(self.failedLockBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedLockBytesLogFile, attrName)
            assert getattr(self.failedLockBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockBytesLogFile.check_attributes_conformity() == False
            assert self.failedLockBytesLogFile.to_dict() == {}
            assert str(self.failedLockBytesLogFile) == "class not conform"

            setattr(self.failedLockBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedLockBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedLockBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedLockBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedLockBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedLockBytesLogFile.to_dict()
        checksum = self.failedLockBytesLogFile.checksum

        assert self.failedLockBytesLogFile.update("not_a_dict") == False
        assert self.failedLockBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedLockBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedLockBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedLockBytesLogFile.checksum == checksum

        with mock.patch.object(FailedLockBytesFile, "to_dict", return_value=False):
            assert self.failedLockBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedLockBytesFile, "from_dict", return_value=False):
            assert self.failedLockBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedLockBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedLockBytesLogFile.check_attributes_conformity() == False

        self.failedLockBytesLogFile.lock()
        assert self.failedLockBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedLockBytesLogFile.from_dict(data) == False