"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedLockLogFile import *

class Test_failedLockLogFile_u(unittest.TestCase):
    """
        testing class of the FailedLockLogFile

            attribute:
                failedLockLogFile: class to test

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
        self.failedLockLogFile = FailedLockLogFile(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="logFileStateError",
            event="failed lock log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockLogFile",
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
        assert isinstance(self.failedLockLogFile, FailedLockLogFile)
        assert isinstance(self.failedLockLogFile, FileStateError)
        assert isinstance(self.failedLockLogFile, ClassStateError)
        assert isinstance(self.failedLockLogFile, ClassStateEvent)
        assert isinstance(self.failedLockLogFile, ClassError)
        assert isinstance(self.failedLockLogFile, LogFileError)
        assert isinstance(self.failedLockLogFile, LogFileEvent)
        assert isinstance(self.failedLockLogFile, ClassEvent)
        assert isinstance(self.failedLockLogFile, Error)
        assert isinstance(self.failedLockLogFile, Event)
        assert isinstance(self.failedLockLogFile, MainClass)
        assert isinstance(self.failedLockLogFile, Exception)

        assert self.failedLockLogFile.id == 1
        assert self.failedLockLogFile.stateName == "readOnly"
        assert self.failedLockLogFile.oldState == "False"
        assert self.failedLockLogFile.newState == "True"
        assert self.failedLockLogFile.targetId == 42
        assert self.failedLockLogFile.eventType == "logFileStateError"
        assert self.failedLockLogFile.event == "failed lock log file"
        assert self.failedLockLogFile.eventCode == 500
        assert self.failedLockLogFile.classType == "FailedLockLogFile"
        assert self.failedLockLogFile.className == "FailedLockLogFile"
        assert self.failedLockLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "failed lock log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockLogFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedLockLogFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockLogFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockLogFile(newState=123)
        with self.assertRaises(TypeError):
            FailedLockLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockLogFile.to_dict()
        createdError = FailedLockLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockLogFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockLogFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockLogFile.to_json()
        createdError = FailedLockLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockLogFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockLogFile.to_bytes()
        createdError = FailedLockLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockLogFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLockLogFile.set_target_from_file, self.failedLockLogFile.set_target_from_instance):
            self.failedLockLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLockLogFile.targetId == 55
            assert self.failedLockLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockLogFile.targetClassName == "CustomFile"
            assert self.failedLockLogFile.targetClassId == 12
            assert self.failedLockLogFile.targetClassCode == 0x120
            assert self.failedLockLogFile.targetFilePath == sourceFile.filePath
            assert self.failedLockLogFile.targetFileName == sourceFile.fileName
            assert self.failedLockLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedLockLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLockLogFile.targetId == 55
            assert self.failedLockLogFile.targetFileSize == sourceFile.fileSize

        self.failedLockLogFile.lock()
        assert self.failedLockLogFile.set_target_from_file(sourceFile) == False
        assert self.failedLockLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLockLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLockLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLockLogFile.update({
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
        assert self.failedLockLogFile.targetFilePath == "data/updated.log"
        assert self.failedLockLogFile.targetFileName == "updated.log"
        assert self.failedLockLogFile.targetFileSize == 88
        assert self.failedLockLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLockLogFile.targetId == 43
        assert self.failedLockLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLockLogFile(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            description="instance of failed lock log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed lock log file error_identity",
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
                FailedLockLogFile.__init_from_dict__(instance.to_dict()),
                FailedLockLogFile.__init_from_json__(instance.to_json()),
                FailedLockLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLockLogFile, FileEvent)
        assert isinstance(self.failedLockLogFile, FileError)
        assert isinstance(self.failedLockLogFile, FileStateError)
        assert isinstance(self.failedLockLogFile, FailedLockFile)
        assert isinstance(self.failedLockLogFile, LogFileEvent)
        assert isinstance(self.failedLockLogFile, LogFileError)
        assert isinstance(self.failedLockLogFile, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedLockLogFile.set_target_from_file, self.failedLockLogFile.set_target_from_instance):
            self.failedLockLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedLockLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockLogFile.targetFilePath == sourceFile.filePath
            assert self.failedLockLogFile.targetLogIsValid == True
            assert self.failedLockLogFile.targetLogEntryCount == 2
            assert self.failedLockLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedLockLogFile.targetLogIsValid == False
            assert self.failedLockLogFile.targetLogEntryCount == 2
            assert self.failedLockLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedLockLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedLockLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedLockLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedLockLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedLockLogFile, attrName, newValue)
            assert getattr(self.failedLockLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockLogFile, attrName, badValue)

            assert getattr(self.failedLockLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedLockLogFile, attrName)
            assert getattr(self.failedLockLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockLogFile.check_attributes_conformity() == False
            assert self.failedLockLogFile.to_dict() == {}
            assert str(self.failedLockLogFile) == "class not conform"

            setattr(self.failedLockLogFile, f"_{attrName}", goodValue)
            assert self.failedLockLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedLockLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedLockLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedLockLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedLockLogFile.to_dict()
        checksum = self.failedLockLogFile.checksum

        assert self.failedLockLogFile.update("not_a_dict") == False
        assert self.failedLockLogFile.update({"unknownKey": 1}) == False
        assert self.failedLockLogFile.from_dict("not_a_dict") == False
        assert self.failedLockLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedLockLogFile.checksum == checksum

        with mock.patch.object(FailedLockFile, "to_dict", return_value=False):
            assert self.failedLockLogFile.to_dict() == {}
        with mock.patch.object(FailedLockFile, "from_dict", return_value=False):
            assert self.failedLockLogFile.from_dict(data) == False
        with mock.patch.object(FailedLockFile, "check_attributes_conformity", return_value=False):
            assert self.failedLockLogFile.check_attributes_conformity() == False

        self.failedLockLogFile.lock()
        assert self.failedLockLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedLockLogFile.from_dict(data) == False