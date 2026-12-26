"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileInactiveError import *

class Test_logFileInactiveError_u(unittest.TestCase):
    """
        testing class of the LogFileInactiveError

            attribute:
                logFileInactiveError: class to test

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
        self.logFileInactiveError = LogFileInactiveError(
            id=1,
            stateName="isActive",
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
            event="log file inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileInactiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInactiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileInactiveError, LogFileInactiveError)
        assert isinstance(self.logFileInactiveError, FileStateError)
        assert isinstance(self.logFileInactiveError, ClassStateError)
        assert isinstance(self.logFileInactiveError, ClassStateEvent)
        assert isinstance(self.logFileInactiveError, ClassError)
        assert isinstance(self.logFileInactiveError, LogFileError)
        assert isinstance(self.logFileInactiveError, LogFileEvent)
        assert isinstance(self.logFileInactiveError, ClassEvent)
        assert isinstance(self.logFileInactiveError, Error)
        assert isinstance(self.logFileInactiveError, Event)
        assert isinstance(self.logFileInactiveError, MainClass)
        assert isinstance(self.logFileInactiveError, Exception)

        assert self.logFileInactiveError.id == 1
        assert self.logFileInactiveError.stateName == "isActive"
        assert self.logFileInactiveError.oldState == "False"
        assert self.logFileInactiveError.newState == "True"
        assert self.logFileInactiveError.targetId == 42
        assert self.logFileInactiveError.eventType == "logFileStateError"
        assert self.logFileInactiveError.event == "log file inactive error"
        assert self.logFileInactiveError.eventCode == 409
        assert self.logFileInactiveError.classType == "LogFileInactiveError"
        assert self.logFileInactiveError.className == "LogFileInactiveError"
        assert self.logFileInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "log file inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileInactiveError):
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
            LogFileInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            LogFileInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            LogFileInactiveError(newState=123)
        with self.assertRaises(TypeError):
            LogFileInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileInactiveError.to_dict()
        createdError = LogFileInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileInactiveError.to_json()
        createdError = LogFileInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileInactiveError.to_bytes()
        createdError = LogFileInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileInactiveError.set_target_from_file, self.logFileInactiveError.set_target_from_instance):
            self.logFileInactiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileInactiveError.targetId == 55
            assert self.logFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.logFileInactiveError.targetClassName == "CustomFile"
            assert self.logFileInactiveError.targetClassId == 12
            assert self.logFileInactiveError.targetClassCode == 0x120
            assert self.logFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.logFileInactiveError.targetFileName == sourceFile.fileName
            assert self.logFileInactiveError.targetFileSize == sourceFile.fileSize
            assert self.logFileInactiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileInactiveError.targetId == 55
            assert self.logFileInactiveError.targetFileSize == sourceFile.fileSize

        self.logFileInactiveError.lock()
        assert self.logFileInactiveError.set_target_from_file(sourceFile) == False
        assert self.logFileInactiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileInactiveError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileInactiveError.update({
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
        assert self.logFileInactiveError.targetFilePath == "data/updated.log"
        assert self.logFileInactiveError.targetFileName == "updated.log"
        assert self.logFileInactiveError.targetFileSize == 88
        assert self.logFileInactiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileInactiveError.targetId == 43
        assert self.logFileInactiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileInactiveError(
            stateName="isActive_identity",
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
            event="log file inactive error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInactiveError_identity",
            description="instance of log file inactive error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInactiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file inactive error_identity",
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
                LogFileInactiveError.__init_from_dict__(instance.to_dict()),
                LogFileInactiveError.__init_from_json__(instance.to_json()),
                LogFileInactiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileInactiveError, FileEvent)
        assert isinstance(self.logFileInactiveError, FileError)
        assert isinstance(self.logFileInactiveError, FileStateError)
        assert isinstance(self.logFileInactiveError, FileInactiveError)
        assert isinstance(self.logFileInactiveError, LogFileEvent)
        assert isinstance(self.logFileInactiveError, LogFileError)
        assert isinstance(self.logFileInactiveError, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileInactiveError.set_target_from_file, self.logFileInactiveError.set_target_from_instance):
            self.logFileInactiveError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.logFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.logFileInactiveError.targetLogIsValid == True
            assert self.logFileInactiveError.targetLogEntryCount == 2
            assert self.logFileInactiveError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileInactiveError.targetLogIsValid == False
            assert self.logFileInactiveError.targetLogEntryCount == 2
            assert self.logFileInactiveError.targetLogDamagedLineCount == 1

            checksum = self.logFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileInactiveError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileInactiveError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileInactiveError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileInactiveError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileInactiveError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileInactiveError, attrName, newValue)
            assert getattr(self.logFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileInactiveError, attrName, badValue)

            assert getattr(self.logFileInactiveError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileInactiveError, attrName)
            assert getattr(self.logFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.logFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.logFileInactiveError.check_attributes_conformity() == False
            assert self.logFileInactiveError.to_dict() == {}
            assert str(self.logFileInactiveError) == "class not conform"

            setattr(self.logFileInactiveError, f"_{attrName}", goodValue)
            assert self.logFileInactiveError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileInactiveError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileInactiveError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileInactiveError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileInactiveError.to_dict()
        checksum = self.logFileInactiveError.checksum

        assert self.logFileInactiveError.update("not_a_dict") == False
        assert self.logFileInactiveError.update({"unknownKey": 1}) == False
        assert self.logFileInactiveError.from_dict("not_a_dict") == False
        assert self.logFileInactiveError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileInactiveError.checksum == checksum

        with mock.patch.object(FileInactiveError, "to_dict", return_value=False):
            assert self.logFileInactiveError.to_dict() == {}
        with mock.patch.object(FileInactiveError, "from_dict", return_value=False):
            assert self.logFileInactiveError.from_dict(data) == False
        with mock.patch.object(FileInactiveError, "check_attributes_conformity", return_value=False):
            assert self.logFileInactiveError.check_attributes_conformity() == False

        self.logFileInactiveError.lock()
        assert self.logFileInactiveError.update({"targetLogIsValid": False}) == False
        assert self.logFileInactiveError.from_dict(data) == False