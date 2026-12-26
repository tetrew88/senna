"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFilePriority import *

class Test_failedChangeLogFilePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeLogFilePriority

            attribute:
                failedChangeLogFilePriority: class to test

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
        self.failedChangeLogFilePriority = FailedChangeLogFilePriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="failed change log file priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeLogFilePriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeLogFilePriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFilePriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeLogFilePriority, FailedChangeLogFilePriority)
        assert isinstance(self.failedChangeLogFilePriority, FileStateError)
        assert isinstance(self.failedChangeLogFilePriority, ClassStateError)
        assert isinstance(self.failedChangeLogFilePriority, ClassStateEvent)
        assert isinstance(self.failedChangeLogFilePriority, ClassError)
        assert isinstance(self.failedChangeLogFilePriority, LogFileError)
        assert isinstance(self.failedChangeLogFilePriority, LogFileEvent)
        assert isinstance(self.failedChangeLogFilePriority, ClassEvent)
        assert isinstance(self.failedChangeLogFilePriority, Error)
        assert isinstance(self.failedChangeLogFilePriority, Event)
        assert isinstance(self.failedChangeLogFilePriority, MainClass)
        assert isinstance(self.failedChangeLogFilePriority, Exception)

        assert self.failedChangeLogFilePriority.id == 1
        assert self.failedChangeLogFilePriority.stateName == "priority"
        assert self.failedChangeLogFilePriority.oldState == "1"
        assert self.failedChangeLogFilePriority.newState == "3"
        assert self.failedChangeLogFilePriority.targetId == 42
        assert self.failedChangeLogFilePriority.eventType == "logFileStateError"
        assert self.failedChangeLogFilePriority.event == "failed change log file priority"
        assert self.failedChangeLogFilePriority.eventCode == 500
        assert self.failedChangeLogFilePriority.classType == "FailedChangeLogFilePriority"
        assert self.failedChangeLogFilePriority.className == "FailedChangeLogFilePriority"
        assert self.failedChangeLogFilePriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeLogFilePriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "failed change log file priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeLogFilePriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeLogFilePriority):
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
            FailedChangeLogFilePriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeLogFilePriority.to_dict()
        createdError = FailedChangeLogFilePriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFilePriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeLogFilePriority.to_json()
        createdError = FailedChangeLogFilePriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFilePriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeLogFilePriority.to_bytes()
        createdError = FailedChangeLogFilePriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeLogFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeLogFilePriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeLogFilePriority.set_target_from_file, self.failedChangeLogFilePriority.set_target_from_instance):
            self.failedChangeLogFilePriority.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeLogFilePriority.targetId == 55
            assert self.failedChangeLogFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeLogFilePriority.targetClassName == "CustomFile"
            assert self.failedChangeLogFilePriority.targetClassId == 12
            assert self.failedChangeLogFilePriority.targetClassCode == 0x120
            assert self.failedChangeLogFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeLogFilePriority.targetFileName == sourceFile.fileName
            assert self.failedChangeLogFilePriority.targetFileSize == sourceFile.fileSize
            assert self.failedChangeLogFilePriority.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeLogFilePriority.targetId == 55
            assert self.failedChangeLogFilePriority.targetFileSize == sourceFile.fileSize

        self.failedChangeLogFilePriority.lock()
        assert self.failedChangeLogFilePriority.set_target_from_file(sourceFile) == False
        assert self.failedChangeLogFilePriority.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeLogFilePriority.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeLogFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeLogFilePriority.update({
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
        assert self.failedChangeLogFilePriority.targetFilePath == "data/updated.log"
        assert self.failedChangeLogFilePriority.targetFileName == "updated.log"
        assert self.failedChangeLogFilePriority.targetFileSize == 88
        assert self.failedChangeLogFilePriority.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeLogFilePriority.targetId == 43
        assert self.failedChangeLogFilePriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeLogFilePriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="failed change log file priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFilePriority_identity",
            description="instance of failed change log file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFilePriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change log file priority error_identity",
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
                FailedChangeLogFilePriority.__init_from_dict__(instance.to_dict()),
                FailedChangeLogFilePriority.__init_from_json__(instance.to_json()),
                FailedChangeLogFilePriority.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeLogFilePriority, FileEvent)
        assert isinstance(self.failedChangeLogFilePriority, FileError)
        assert isinstance(self.failedChangeLogFilePriority, FileStateError)
        assert isinstance(self.failedChangeLogFilePriority, FailedChangeFilePriority)
        assert isinstance(self.failedChangeLogFilePriority, LogFileEvent)
        assert isinstance(self.failedChangeLogFilePriority, LogFileError)
        assert isinstance(self.failedChangeLogFilePriority, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeLogFilePriority.set_target_from_file, self.failedChangeLogFilePriority.set_target_from_instance):
            self.failedChangeLogFilePriority.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeLogFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeLogFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeLogFilePriority.targetLogIsValid == True
            assert self.failedChangeLogFilePriority.targetLogEntryCount == 2
            assert self.failedChangeLogFilePriority.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedChangeLogFilePriority.targetLogIsValid == False
            assert self.failedChangeLogFilePriority.targetLogEntryCount == 2
            assert self.failedChangeLogFilePriority.targetLogDamagedLineCount == 1

            checksum = self.failedChangeLogFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeLogFilePriority.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedChangeLogFilePriority()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedChangeLogFilePriority(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedChangeLogFilePriority, attrName, newValue)
            assert getattr(self.failedChangeLogFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeLogFilePriority, attrName, badValue)

            assert getattr(self.failedChangeLogFilePriority, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeLogFilePriority, attrName)
            assert getattr(self.failedChangeLogFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeLogFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeLogFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeLogFilePriority.check_attributes_conformity() == False
            assert self.failedChangeLogFilePriority.to_dict() == {}
            assert str(self.failedChangeLogFilePriority) == "class not conform"

            setattr(self.failedChangeLogFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeLogFilePriority.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedChangeLogFilePriority.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedChangeLogFilePriority.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedChangeLogFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeLogFilePriority
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedChangeLogFilePriority.to_dict()
        checksum = self.failedChangeLogFilePriority.checksum

        assert self.failedChangeLogFilePriority.update("not_a_dict") == False
        assert self.failedChangeLogFilePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeLogFilePriority.from_dict("not_a_dict") == False
        assert self.failedChangeLogFilePriority.from_dict({"targetLogIsValid": False}) == False
        assert self.failedChangeLogFilePriority.checksum == checksum

        with mock.patch.object(FailedChangeFilePriority, "to_dict", return_value=False):
            assert self.failedChangeLogFilePriority.to_dict() == {}
        with mock.patch.object(FailedChangeFilePriority, "from_dict", return_value=False):
            assert self.failedChangeLogFilePriority.from_dict(data) == False
        with mock.patch.object(FailedChangeFilePriority, "check_attributes_conformity", return_value=False):
            assert self.failedChangeLogFilePriority.check_attributes_conformity() == False

        self.failedChangeLogFilePriority.lock()
        assert self.failedChangeLogFilePriority.update({"targetLogIsValid": False}) == False
        assert self.failedChangeLogFilePriority.from_dict(data) == False