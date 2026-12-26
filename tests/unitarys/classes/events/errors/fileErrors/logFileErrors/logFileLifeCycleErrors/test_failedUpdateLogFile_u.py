"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFile import *

class Test_failedUpdateLogFile_u(unittest.TestCase):
    """
        testing class of the FailedUpdateLogFile

            attribute:
                failedUpdateLogFile: class to test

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
        self.failedUpdateLogFile = FailedUpdateLogFile(
            id=1,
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
            eventType="logFileLifeCycleError",
            event="failed update log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateLogFile, FailedUpdateLogFile)
        assert isinstance(self.failedUpdateLogFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateLogFile, ClassLifeCycleError)
        assert isinstance(self.failedUpdateLogFile, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateLogFile, ClassError)
        assert isinstance(self.failedUpdateLogFile, LogFileError)
        assert isinstance(self.failedUpdateLogFile, LogFileEvent)
        assert isinstance(self.failedUpdateLogFile, ClassEvent)
        assert isinstance(self.failedUpdateLogFile, Error)
        assert isinstance(self.failedUpdateLogFile, Event)
        assert isinstance(self.failedUpdateLogFile, MainClass)
        assert isinstance(self.failedUpdateLogFile, Exception)

        assert self.failedUpdateLogFile.id == 1
        assert self.failedUpdateLogFile.targetId == 42
        assert self.failedUpdateLogFile.eventType == "logFileLifeCycleError"
        assert self.failedUpdateLogFile.event == "failed update log file"
        assert self.failedUpdateLogFile.eventCode == 500
        assert self.failedUpdateLogFile.classType == "FailedUpdateLogFile"
        assert self.failedUpdateLogFile.className == "FailedUpdateLogFile"
        assert self.failedUpdateLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileLifeCycleError"
        assert defaultErr.event == "failed update log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateLogFile):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateLogFile.to_dict()
        createdError = FailedUpdateLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateLogFile.to_json()
        createdError = FailedUpdateLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateLogFile.to_bytes()
        createdError = FailedUpdateLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateLogFile.set_target_from_file, self.failedUpdateLogFile.set_target_from_instance):
            self.failedUpdateLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateLogFile.targetId == 55
            assert self.failedUpdateLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateLogFile.targetClassName == "CustomFile"
            assert self.failedUpdateLogFile.targetClassId == 12
            assert self.failedUpdateLogFile.targetClassCode == 0x120
            assert self.failedUpdateLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateLogFile.targetFileName == sourceFile.fileName
            assert self.failedUpdateLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateLogFile.targetId == 55
            assert self.failedUpdateLogFile.targetFileSize == sourceFile.fileSize

        self.failedUpdateLogFile.lock()
        assert self.failedUpdateLogFile.set_target_from_file(sourceFile) == False
        assert self.failedUpdateLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateLogFile.update({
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
        assert self.failedUpdateLogFile.targetFilePath == "data/updated.log"
        assert self.failedUpdateLogFile.targetFileName == "updated.log"
        assert self.failedUpdateLogFile.targetFileSize == 88
        assert self.failedUpdateLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateLogFile.targetId == 43
        assert self.failedUpdateLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateLogFile(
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
            eventType="fileLifeCycleError_identity",
            event="failed update file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFile_identity",
            description="instance of failed update log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update log file error_identity",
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
                FailedUpdateLogFile.__init_from_dict__(instance.to_dict()),
                FailedUpdateLogFile.__init_from_json__(instance.to_json()),
                FailedUpdateLogFile.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateLogFile, FileEvent)
        assert isinstance(self.failedUpdateLogFile, FileError)
        assert isinstance(self.failedUpdateLogFile, FileLifeCycleError)
        assert isinstance(self.failedUpdateLogFile, FailedUpdateFile)
        assert isinstance(self.failedUpdateLogFile, LogFileEvent)
        assert isinstance(self.failedUpdateLogFile, LogFileError)
        assert isinstance(self.failedUpdateLogFile, LogFileLifeCycleError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateLogFile.set_target_from_file, self.failedUpdateLogFile.set_target_from_instance):
            self.failedUpdateLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUpdateLogFile.targetLogIsValid == True
            assert self.failedUpdateLogFile.targetLogEntryCount == 2
            assert self.failedUpdateLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateLogFile.targetLogIsValid == False
            assert self.failedUpdateLogFile.targetLogEntryCount == 2
            assert self.failedUpdateLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateLogFile, attrName, newValue)
            assert getattr(self.failedUpdateLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateLogFile, attrName, badValue)

            assert getattr(self.failedUpdateLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateLogFile, attrName)
            assert getattr(self.failedUpdateLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateLogFile.check_attributes_conformity() == False
            assert self.failedUpdateLogFile.to_dict() == {}
            assert str(self.failedUpdateLogFile) == "class not conform"

            setattr(self.failedUpdateLogFile, f"_{attrName}", goodValue)
            assert self.failedUpdateLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateLogFile.to_dict()
        checksum = self.failedUpdateLogFile.checksum

        assert self.failedUpdateLogFile.update("not_a_dict") == False
        assert self.failedUpdateLogFile.update({"unknownKey": 1}) == False
        assert self.failedUpdateLogFile.from_dict("not_a_dict") == False
        assert self.failedUpdateLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateLogFile.checksum == checksum

        with mock.patch.object(FailedUpdateFile, "to_dict", return_value=False):
            assert self.failedUpdateLogFile.to_dict() == {}
        with mock.patch.object(FailedUpdateFile, "from_dict", return_value=False):
            assert self.failedUpdateLogFile.from_dict(data) == False
        with mock.patch.object(FailedUpdateFile, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateLogFile.check_attributes_conformity() == False

        self.failedUpdateLogFile.lock()
        assert self.failedUpdateLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateLogFile.from_dict(data) == False