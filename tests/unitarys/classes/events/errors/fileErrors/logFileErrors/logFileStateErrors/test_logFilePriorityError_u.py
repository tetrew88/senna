"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFilePriorityError import *

class Test_logFilePriorityError_u(unittest.TestCase):
    """
        testing class of the LogFilePriorityError

            attribute:
                logFilePriorityError: class to test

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
        self.logFilePriorityError = LogFilePriorityError(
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
            event="log file priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFilePriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFilePriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFilePriorityError, LogFilePriorityError)
        assert isinstance(self.logFilePriorityError, FileStateError)
        assert isinstance(self.logFilePriorityError, ClassStateError)
        assert isinstance(self.logFilePriorityError, ClassStateEvent)
        assert isinstance(self.logFilePriorityError, ClassError)
        assert isinstance(self.logFilePriorityError, LogFileError)
        assert isinstance(self.logFilePriorityError, LogFileEvent)
        assert isinstance(self.logFilePriorityError, ClassEvent)
        assert isinstance(self.logFilePriorityError, Error)
        assert isinstance(self.logFilePriorityError, Event)
        assert isinstance(self.logFilePriorityError, MainClass)
        assert isinstance(self.logFilePriorityError, Exception)

        assert self.logFilePriorityError.id == 1
        assert self.logFilePriorityError.stateName == "priority"
        assert self.logFilePriorityError.oldState == "1"
        assert self.logFilePriorityError.newState == "3"
        assert self.logFilePriorityError.targetId == 42
        assert self.logFilePriorityError.eventType == "logFileStateError"
        assert self.logFilePriorityError.event == "log file priority error"
        assert self.logFilePriorityError.eventCode == 403
        assert self.logFilePriorityError.classType == "LogFilePriorityError"
        assert self.logFilePriorityError.className == "LogFilePriorityError"
        assert self.logFilePriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFilePriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "log file priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFilePriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFilePriorityError):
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
            LogFilePriorityError(stateName=123)
        with self.assertRaises(TypeError):
            LogFilePriorityError(oldState=123)
        with self.assertRaises(TypeError):
            LogFilePriorityError(newState=123)
        with self.assertRaises(TypeError):
            LogFilePriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFilePriorityError.to_dict()
        createdError = LogFilePriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFilePriorityError)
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
            LogFilePriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFilePriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFilePriorityError.to_json()
        createdError = LogFilePriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFilePriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFilePriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFilePriorityError.to_bytes()
        createdError = LogFilePriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFilePriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFilePriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFilePriorityError.set_target_from_file, self.logFilePriorityError.set_target_from_instance):
            self.logFilePriorityError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFilePriorityError.targetId == 55
            assert self.logFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.logFilePriorityError.targetClassName == "CustomFile"
            assert self.logFilePriorityError.targetClassId == 12
            assert self.logFilePriorityError.targetClassCode == 0x120
            assert self.logFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.logFilePriorityError.targetFileName == sourceFile.fileName
            assert self.logFilePriorityError.targetFileSize == sourceFile.fileSize
            assert self.logFilePriorityError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFilePriorityError.targetId == 55
            assert self.logFilePriorityError.targetFileSize == sourceFile.fileSize

        self.logFilePriorityError.lock()
        assert self.logFilePriorityError.set_target_from_file(sourceFile) == False
        assert self.logFilePriorityError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFilePriorityError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFilePriorityError.update({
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
        assert self.logFilePriorityError.targetFilePath == "data/updated.log"
        assert self.logFilePriorityError.targetFileName == "updated.log"
        assert self.logFilePriorityError.targetFileSize == 88
        assert self.logFilePriorityError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFilePriorityError.targetId == 43
        assert self.logFilePriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFilePriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="log file priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FilePriorityError_identity",
            description="instance of log file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file priority error_identity",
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
                LogFilePriorityError.__init_from_dict__(instance.to_dict()),
                LogFilePriorityError.__init_from_json__(instance.to_json()),
                LogFilePriorityError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFilePriorityError, FileEvent)
        assert isinstance(self.logFilePriorityError, FileError)
        assert isinstance(self.logFilePriorityError, FileStateError)
        assert isinstance(self.logFilePriorityError, FilePriorityError)
        assert isinstance(self.logFilePriorityError, LogFileEvent)
        assert isinstance(self.logFilePriorityError, LogFileError)
        assert isinstance(self.logFilePriorityError, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFilePriorityError.set_target_from_file, self.logFilePriorityError.set_target_from_instance):
            self.logFilePriorityError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.logFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.logFilePriorityError.targetLogIsValid == True
            assert self.logFilePriorityError.targetLogEntryCount == 2
            assert self.logFilePriorityError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFilePriorityError.targetLogIsValid == False
            assert self.logFilePriorityError.targetLogEntryCount == 2
            assert self.logFilePriorityError.targetLogDamagedLineCount == 1

            checksum = self.logFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.logFilePriorityError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFilePriorityError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFilePriorityError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFilePriorityError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFilePriorityError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFilePriorityError, attrName, newValue)
            assert getattr(self.logFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFilePriorityError, attrName, badValue)

            assert getattr(self.logFilePriorityError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFilePriorityError, attrName)
            assert getattr(self.logFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.logFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.logFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.logFilePriorityError.check_attributes_conformity() == False
            assert self.logFilePriorityError.to_dict() == {}
            assert str(self.logFilePriorityError) == "class not conform"

            setattr(self.logFilePriorityError, f"_{attrName}", goodValue)
            assert self.logFilePriorityError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFilePriorityError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFilePriorityError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFilePriorityError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFilePriorityError.to_dict()
        checksum = self.logFilePriorityError.checksum

        assert self.logFilePriorityError.update("not_a_dict") == False
        assert self.logFilePriorityError.update({"unknownKey": 1}) == False
        assert self.logFilePriorityError.from_dict("not_a_dict") == False
        assert self.logFilePriorityError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFilePriorityError.checksum == checksum

        with mock.patch.object(FilePriorityError, "to_dict", return_value=False):
            assert self.logFilePriorityError.to_dict() == {}
        with mock.patch.object(FilePriorityError, "from_dict", return_value=False):
            assert self.logFilePriorityError.from_dict(data) == False
        with mock.patch.object(FilePriorityError, "check_attributes_conformity", return_value=False):
            assert self.logFilePriorityError.check_attributes_conformity() == False

        self.logFilePriorityError.lock()
        assert self.logFilePriorityError.update({"targetLogIsValid": False}) == False
        assert self.logFilePriorityError.from_dict(data) == False