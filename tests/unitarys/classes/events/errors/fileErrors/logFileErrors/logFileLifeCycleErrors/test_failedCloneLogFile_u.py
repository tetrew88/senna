"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCloneLogFile import *

class Test_failedCloneLogFile_u(unittest.TestCase):
    """
        testing class of the FailedCloneLogFile

            attribute:
                failedCloneLogFile: class to test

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
        self.failedCloneLogFile = FailedCloneLogFile(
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
            event="failed clone log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCloneLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCloneLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCloneFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCloneLogFile, FailedCloneLogFile)
        assert isinstance(self.failedCloneLogFile, FileLifeCycleError)
        assert isinstance(self.failedCloneLogFile, ClassLifeCycleError)
        assert isinstance(self.failedCloneLogFile, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneLogFile, ClassError)
        assert isinstance(self.failedCloneLogFile, LogFileError)
        assert isinstance(self.failedCloneLogFile, LogFileEvent)
        assert isinstance(self.failedCloneLogFile, ClassEvent)
        assert isinstance(self.failedCloneLogFile, Error)
        assert isinstance(self.failedCloneLogFile, Event)
        assert isinstance(self.failedCloneLogFile, MainClass)
        assert isinstance(self.failedCloneLogFile, Exception)

        assert self.failedCloneLogFile.id == 1
        assert self.failedCloneLogFile.targetId == 42
        assert self.failedCloneLogFile.eventType == "logFileLifeCycleError"
        assert self.failedCloneLogFile.event == "failed clone log file"
        assert self.failedCloneLogFile.eventCode == 500
        assert self.failedCloneLogFile.classType == "FailedCloneLogFile"
        assert self.failedCloneLogFile.className == "FailedCloneLogFile"
        assert self.failedCloneLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCloneLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileLifeCycleError"
        assert defaultErr.event == "failed clone log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCloneLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCloneLogFile):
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
            FailedCloneLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCloneLogFile.to_dict()
        createdError = FailedCloneLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCloneLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneLogFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCloneLogFile.to_json()
        createdError = FailedCloneLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCloneLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneLogFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCloneLogFile.to_bytes()
        createdError = FailedCloneLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCloneLogFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneLogFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCloneLogFile.set_target_from_file, self.failedCloneLogFile.set_target_from_instance):
            self.failedCloneLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCloneLogFile.targetId == 55
            assert self.failedCloneLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneLogFile.targetClassName == "CustomFile"
            assert self.failedCloneLogFile.targetClassId == 12
            assert self.failedCloneLogFile.targetClassCode == 0x120
            assert self.failedCloneLogFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneLogFile.targetFileName == sourceFile.fileName
            assert self.failedCloneLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedCloneLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCloneLogFile.targetId == 55
            assert self.failedCloneLogFile.targetFileSize == sourceFile.fileSize

        self.failedCloneLogFile.lock()
        assert self.failedCloneLogFile.set_target_from_file(sourceFile) == False
        assert self.failedCloneLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCloneLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCloneLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCloneLogFile.update({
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
        assert self.failedCloneLogFile.targetFilePath == "data/updated.log"
        assert self.failedCloneLogFile.targetFileName == "updated.log"
        assert self.failedCloneLogFile.targetFileSize == 88
        assert self.failedCloneLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCloneLogFile.targetId == 43
        assert self.failedCloneLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCloneLogFile(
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
            event="failed clone file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCloneFile_identity",
            description="instance of failed clone log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCloneFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed clone log file error_identity",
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
                FailedCloneLogFile.__init_from_dict__(instance.to_dict()),
                FailedCloneLogFile.__init_from_json__(instance.to_json()),
                FailedCloneLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCloneLogFile, FileEvent)
        assert isinstance(self.failedCloneLogFile, FileError)
        assert isinstance(self.failedCloneLogFile, FileLifeCycleError)
        assert isinstance(self.failedCloneLogFile, FailedCloneFile)
        assert isinstance(self.failedCloneLogFile, LogFileEvent)
        assert isinstance(self.failedCloneLogFile, LogFileError)
        assert isinstance(self.failedCloneLogFile, LogFileLifeCycleError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCloneLogFile.set_target_from_file, self.failedCloneLogFile.set_target_from_instance):
            self.failedCloneLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCloneLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedCloneLogFile.targetFilePath == sourceFile.filePath
            assert self.failedCloneLogFile.targetLogIsValid == True
            assert self.failedCloneLogFile.targetLogEntryCount == 2
            assert self.failedCloneLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCloneLogFile.targetLogIsValid == False
            assert self.failedCloneLogFile.targetLogEntryCount == 2
            assert self.failedCloneLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedCloneLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCloneLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCloneLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCloneLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCloneLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCloneLogFile, attrName, newValue)
            assert getattr(self.failedCloneLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneLogFile, attrName, badValue)

            assert getattr(self.failedCloneLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCloneLogFile, attrName)
            assert getattr(self.failedCloneLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCloneLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedCloneLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedCloneLogFile.check_attributes_conformity() == False
            assert self.failedCloneLogFile.to_dict() == {}
            assert str(self.failedCloneLogFile) == "class not conform"

            setattr(self.failedCloneLogFile, f"_{attrName}", goodValue)
            assert self.failedCloneLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCloneLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCloneLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCloneLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCloneLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCloneLogFile.to_dict()
        checksum = self.failedCloneLogFile.checksum

        assert self.failedCloneLogFile.update("not_a_dict") == False
        assert self.failedCloneLogFile.update({"unknownKey": 1}) == False
        assert self.failedCloneLogFile.from_dict("not_a_dict") == False
        assert self.failedCloneLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCloneLogFile.checksum == checksum

        with mock.patch.object(FailedCloneFile, "to_dict", return_value=False):
            assert self.failedCloneLogFile.to_dict() == {}
        with mock.patch.object(FailedCloneFile, "from_dict", return_value=False):
            assert self.failedCloneLogFile.from_dict(data) == False
        with mock.patch.object(FailedCloneFile, "check_attributes_conformity", return_value=False):
            assert self.failedCloneLogFile.check_attributes_conformity() == False

        self.failedCloneLogFile.lock()
        assert self.failedCloneLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedCloneLogFile.from_dict(data) == False