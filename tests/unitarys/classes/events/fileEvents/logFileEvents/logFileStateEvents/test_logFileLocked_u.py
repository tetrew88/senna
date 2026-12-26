"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileLocked import *

class Test_logFileLocked_u(unittest.TestCase):
    """
        testing class of the LogFileLocked

            attribute:
                logFileLocked: class to test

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
        self.logFileLocked = LogFileLocked(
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
            eventType="logFileLocked",
            event="log file locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileLocked, LogFileLocked)
        assert isinstance(self.logFileLocked, FileStateChanged)
        assert isinstance(self.logFileLocked, FileStateEvent)
        assert isinstance(self.logFileLocked, ClassStateEvent)
        assert isinstance(self.logFileLocked, LogFileEvent)
        assert isinstance(self.logFileLocked, ClassEvent)
        assert isinstance(self.logFileLocked, Event)
        assert isinstance(self.logFileLocked, MainClass)
        assert isinstance(self.logFileLocked, Exception)

        assert self.logFileLocked.id == 1
        assert self.logFileLocked.stateName == "readOnly"
        assert self.logFileLocked.oldState == "False"
        assert self.logFileLocked.newState == "True"
        assert self.logFileLocked.targetFilePath == "data/report.log"
        assert self.logFileLocked.targetFileName == "report.log"
        assert self.logFileLocked.targetFileSize == 100
        assert self.logFileLocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileLocked.targetId == 42
        assert self.logFileLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileLocked.targetClassName == "TestTargetFile"
        assert self.logFileLocked.targetClassId == 10
        assert self.logFileLocked.targetClassCode == 0x100
        assert self.logFileLocked.eventType == "logFileLocked"
        assert self.logFileLocked.event == "log file locked"
        assert self.logFileLocked.classType == "LogFileLocked"
        assert self.logFileLocked.className == "LogFileLocked"
        assert self.logFileLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileLocked = LogFileLocked(readOnly=False)
        assert defaultFileLocked.id == 0
        assert defaultFileLocked.stateName == "readOnly"
        assert defaultFileLocked.oldState == "False"
        assert defaultFileLocked.newState == "True"
        assert defaultFileLocked.targetId == 0
        assert defaultFileLocked.targetClassUuid == ""
        assert defaultFileLocked.eventType == "logFileStateEvent"
        assert defaultFileLocked.event == "log file locked"
        assert defaultFileLocked.classType == "LogFileLocked"
        assert defaultFileLocked.className == "LogFileLocked"
        assert defaultFileLocked.isConform == True

        with self.assertRaises(LogFileLocked):
            raise defaultFileLocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileLocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileLocked
        with self.assertRaises(LogFileEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassEvent):
            raise defaultFileLocked
        with self.assertRaises(Event):
            raise defaultFileLocked

        with self.assertRaises(TypeError):
            LogFileLocked(stateName=123)
        with self.assertRaises(TypeError):
            LogFileLocked(oldState=123)
        with self.assertRaises(TypeError):
            LogFileLocked(newState=123)
        with self.assertRaises(TypeError):
            LogFileLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileLocked.to_dict()
        createdEvent = LogFileLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "logFileLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileLocked.to_json()
        createdEvent = LogFileLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileLocked.id
        assert createdEvent.stateName == self.logFileLocked.stateName
        assert createdEvent.oldState == self.logFileLocked.oldState
        assert createdEvent.newState == self.logFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileLocked.to_bytes()
        createdEvent = LogFileLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileLocked.id
        assert createdEvent.stateName == self.logFileLocked.stateName
        assert createdEvent.oldState == self.logFileLocked.oldState
        assert createdEvent.newState == self.logFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileLocked.set_target_from_file, self.logFileLocked.set_target_from_instance):
            self.logFileLocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileLocked.targetId == 55
            assert self.logFileLocked.targetClassUuid == sourceFile.uuid
            assert self.logFileLocked.targetClassName == "CustomFile"
            assert self.logFileLocked.targetClassId == 12
            assert self.logFileLocked.targetClassCode == 0x120
            assert self.logFileLocked.targetFilePath == sourceFile.filePath
            assert self.logFileLocked.targetFileName == sourceFile.fileName
            assert self.logFileLocked.targetFileSize == sourceFile.fileSize
            assert self.logFileLocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileLocked.targetId == 55
            assert self.logFileLocked.targetFileSize == sourceFile.fileSize

        self.logFileLocked.lock()
        assert self.logFileLocked.set_target_from_file(sourceFile) == False
        assert self.logFileLocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileLocked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileLocked.update({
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
        assert self.logFileLocked.targetFilePath == "data/updated.log"
        assert self.logFileLocked.targetFileName == "updated.log"
        assert self.logFileLocked.targetFileSize == 88
        assert self.logFileLocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileLocked.targetId == 43
        assert self.logFileLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileLocked(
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
            eventType="fileStateEvent_identity",
            event="log file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of log file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file locked event_identity",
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
                LogFileLocked.__init_from_dict__(instance.to_dict()),
                LogFileLocked.__init_from_json__(instance.to_json()),
                LogFileLocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileLocked, FileEvent)
        assert isinstance(self.logFileLocked, FileStateEvent)
        assert isinstance(self.logFileLocked, FileStateChanged)
        assert isinstance(self.logFileLocked, FileLocked)
        assert isinstance(self.logFileLocked, LogFileEvent)
        assert isinstance(self.logFileLocked, LogFileStateEvent)
        assert isinstance(self.logFileLocked, LogFileStateChanged)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileLocked.set_target_from_file, self.logFileLocked.set_target_from_instance):
            self.logFileLocked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileLocked.targetClassUuid == sourceFile.uuid
            assert self.logFileLocked.targetFilePath == sourceFile.filePath
            assert self.logFileLocked.targetLogIsValid == True
            assert self.logFileLocked.targetLogEntryCount == 2
            assert self.logFileLocked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileLocked.targetLogIsValid == False
            assert self.logFileLocked.targetLogEntryCount == 2
            assert self.logFileLocked.targetLogDamagedLineCount == 1

            checksum = self.logFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.logFileLocked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileLocked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileLocked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileLocked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileLocked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileLocked, attrName, newValue)
            assert getattr(self.logFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileLocked, attrName, badValue)

            assert getattr(self.logFileLocked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileLocked, attrName)
            assert getattr(self.logFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.logFileLocked, f"_{attrName}", badValue)
            assert getattr(self.logFileLocked, f"check_{attrName}_conformity")() == False
            assert self.logFileLocked.check_attributes_conformity() == False
            assert self.logFileLocked.to_dict() == {}
            assert str(self.logFileLocked) == "class not conform"

            setattr(self.logFileLocked, f"_{attrName}", goodValue)
            assert self.logFileLocked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileLocked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileLocked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileLocked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileLocked.to_dict()
        checksum = self.logFileLocked.checksum

        assert self.logFileLocked.update("not_a_dict") == False
        assert self.logFileLocked.update({"unknownKey": 1}) == False
        assert self.logFileLocked.from_dict("not_a_dict") == False
        assert self.logFileLocked.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileLocked.checksum == checksum

        with mock.patch.object(FileLocked, "to_dict", return_value=False):
            assert self.logFileLocked.to_dict() == {}
        with mock.patch.object(FileLocked, "from_dict", return_value=False):
            assert self.logFileLocked.from_dict(data) == False
        with mock.patch.object(FileLocked, "check_attributes_conformity", return_value=False):
            assert self.logFileLocked.check_attributes_conformity() == False

        self.logFileLocked.lock()
        assert self.logFileLocked.update({"targetLogIsValid": False}) == False
        assert self.logFileLocked.from_dict(data) == False