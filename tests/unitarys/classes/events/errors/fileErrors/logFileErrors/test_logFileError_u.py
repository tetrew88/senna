"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileError import *

class Test_logFileError_u(unittest.TestCase):
    """
        testing class of the LogFileError

            attribute:
                logFileError: class to test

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
        self.logFileError = LogFileError(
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
            eventType="logFileError",
            event="log file error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="LogFileError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileError, LogFileError)
        assert isinstance(self.logFileError, LogFileEvent)
        assert isinstance(self.logFileError, ClassError)
        assert isinstance(self.logFileError, ClassEvent)
        assert isinstance(self.logFileError, Error)
        assert isinstance(self.logFileError, Event)
        assert isinstance(self.logFileError, MainClass)
        assert isinstance(self.logFileError, Exception)

        assert self.logFileError.id == 1
        assert self.logFileError.targetId == 42
        assert self.logFileError.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileError.targetClassName == "TestTargetFile"
        assert self.logFileError.targetClassId == 10
        assert self.logFileError.targetClassCode == 0x100
        assert self.logFileError.eventId == 20
        assert self.logFileError.eventType == "logFileError"
        assert self.logFileError.event == "log file error"
        assert self.logFileError.eventCode == 500
        assert self.logFileError.eventLevel == 3
        assert self.logFileError.classType == "LogFileError"
        assert self.logFileError.className == "LogFileError"
        assert self.logFileError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileError"
        assert defaultErr.event == "log file error"
        assert defaultErr.classType == "LogFileError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            LogFileError(targetId="bad_int")
        with self.assertRaises(TypeError):
            LogFileError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            LogFileError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileError.to_dict()
        createdError = LogFileError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "logFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileError.to_json()
        createdError = LogFileError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.logFileError.targetId
        assert createdError.eventType == "logFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileError.to_bytes()
        createdError = LogFileError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.logFileError.targetId
        assert createdError.eventType == "logFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileError.set_target_from_file, self.logFileError.set_target_from_instance):
            self.logFileError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileError.targetId == 55
            assert self.logFileError.targetClassUuid == sourceFile.uuid
            assert self.logFileError.targetClassName == "CustomFile"
            assert self.logFileError.targetClassId == 12
            assert self.logFileError.targetClassCode == 0x120
            assert self.logFileError.targetFilePath == sourceFile.filePath
            assert self.logFileError.targetFileName == sourceFile.fileName
            assert self.logFileError.targetFileSize == sourceFile.fileSize
            assert self.logFileError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileError.targetId == 55
            assert self.logFileError.targetFileSize == sourceFile.fileSize

        self.logFileError.lock()
        assert self.logFileError.set_target_from_file(sourceFile) == False
        assert self.logFileError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileError.update({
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
        assert self.logFileError.targetFilePath == "data/updated.log"
        assert self.logFileError.targetFileName == "updated.log"
        assert self.logFileError.targetFileSize == 88
        assert self.logFileError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileError.targetId == 43
        assert self.logFileError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileError(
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
            eventType="fileError_identity",
            event="log file error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileError_identity",
            description="instance of log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all log file error of the core_identity",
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
                LogFileError.__init_from_dict__(instance.to_dict()),
                LogFileError.__init_from_json__(instance.to_json()),
                LogFileError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileError, FileEvent)
        assert isinstance(self.logFileError, FileError)
        assert isinstance(self.logFileError, LogFileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileError.set_target_from_file, self.logFileError.set_target_from_instance):
            self.logFileError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileError.targetClassUuid == sourceFile.uuid
            assert self.logFileError.targetFilePath == sourceFile.filePath
            assert self.logFileError.targetLogIsValid == True
            assert self.logFileError.targetLogEntryCount == 2
            assert self.logFileError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileError.targetLogIsValid == False
            assert self.logFileError.targetLogEntryCount == 2
            assert self.logFileError.targetLogDamagedLineCount == 1

            checksum = self.logFileError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileError, attrName, newValue)
            assert getattr(self.logFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileError, attrName, badValue)

            assert getattr(self.logFileError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileError, attrName)
            assert getattr(self.logFileError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileError, f"_{attrName}", badValue)
            assert getattr(self.logFileError, f"check_{attrName}_conformity")() == False
            assert self.logFileError.check_attributes_conformity() == False
            assert self.logFileError.to_dict() == {}
            assert str(self.logFileError) == "class not conform"

            setattr(self.logFileError, f"_{attrName}", goodValue)
            assert self.logFileError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)