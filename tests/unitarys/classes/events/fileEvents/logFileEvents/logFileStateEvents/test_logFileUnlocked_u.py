"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileUnlocked import *

class Test_logFileUnlocked_u(unittest.TestCase):
    """
        testing class of the LogFileUnlocked

            attribute:
                logFileUnlocked: class to test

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
        self.logFileUnlocked = LogFileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="logFileUnlocked",
            event="log file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileUnlocked, LogFileUnlocked)
        assert isinstance(self.logFileUnlocked, FileStateChanged)
        assert isinstance(self.logFileUnlocked, FileStateEvent)
        assert isinstance(self.logFileUnlocked, ClassStateEvent)
        assert isinstance(self.logFileUnlocked, LogFileEvent)
        assert isinstance(self.logFileUnlocked, ClassEvent)
        assert isinstance(self.logFileUnlocked, Event)
        assert isinstance(self.logFileUnlocked, MainClass)
        assert isinstance(self.logFileUnlocked, Exception)

        assert self.logFileUnlocked.id == 1
        assert self.logFileUnlocked.stateName == "readOnly"
        assert self.logFileUnlocked.oldState == "True"
        assert self.logFileUnlocked.newState == "False"
        assert self.logFileUnlocked.targetFilePath == "data/report.log"
        assert self.logFileUnlocked.targetFileName == "report.log"
        assert self.logFileUnlocked.targetFileSize == 100
        assert self.logFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileUnlocked.targetId == 42
        assert self.logFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileUnlocked.targetClassName == "TestTargetFile"
        assert self.logFileUnlocked.targetClassId == 10
        assert self.logFileUnlocked.targetClassCode == 0x100
        assert self.logFileUnlocked.eventType == "logFileUnlocked"
        assert self.logFileUnlocked.event == "log file unlocked"
        assert self.logFileUnlocked.classType == "LogFileUnlocked"
        assert self.logFileUnlocked.className == "LogFileUnlocked"
        assert self.logFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = LogFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "logFileStateEvent"
        assert defaultFileUnlocked.event == "log file unlocked"
        assert defaultFileUnlocked.classType == "LogFileUnlocked"
        assert defaultFileUnlocked.className == "LogFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(LogFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(LogFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            LogFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            LogFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            LogFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            LogFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileUnlocked.to_dict()
        createdEvent = LogFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileUnlocked)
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
        assert createdEvent.eventType == "logFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileUnlocked.to_json()
        createdEvent = LogFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileUnlocked.id
        assert createdEvent.stateName == self.logFileUnlocked.stateName
        assert createdEvent.oldState == self.logFileUnlocked.oldState
        assert createdEvent.newState == self.logFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileUnlocked.to_bytes()
        createdEvent = LogFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileUnlocked.id
        assert createdEvent.stateName == self.logFileUnlocked.stateName
        assert createdEvent.oldState == self.logFileUnlocked.oldState
        assert createdEvent.newState == self.logFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileUnlocked.set_target_from_file, self.logFileUnlocked.set_target_from_instance):
            self.logFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileUnlocked.targetId == 55
            assert self.logFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.logFileUnlocked.targetClassName == "CustomFile"
            assert self.logFileUnlocked.targetClassId == 12
            assert self.logFileUnlocked.targetClassCode == 0x120
            assert self.logFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.logFileUnlocked.targetFileName == sourceFile.fileName
            assert self.logFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.logFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileUnlocked.targetId == 55
            assert self.logFileUnlocked.targetFileSize == sourceFile.fileSize

        self.logFileUnlocked.lock()
        assert self.logFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.logFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileUnlocked.update({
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
        assert self.logFileUnlocked.targetFilePath == "data/updated.log"
        assert self.logFileUnlocked.targetFileName == "updated.log"
        assert self.logFileUnlocked.targetFileSize == 88
        assert self.logFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileUnlocked.targetId == 43
        assert self.logFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="log file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of log file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file unlocked event_identity",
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
                LogFileUnlocked.__init_from_dict__(instance.to_dict()),
                LogFileUnlocked.__init_from_json__(instance.to_json()),
                LogFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileUnlocked, FileEvent)
        assert isinstance(self.logFileUnlocked, FileStateEvent)
        assert isinstance(self.logFileUnlocked, FileStateChanged)
        assert isinstance(self.logFileUnlocked, FileUnlocked)
        assert isinstance(self.logFileUnlocked, LogFileEvent)
        assert isinstance(self.logFileUnlocked, LogFileStateEvent)
        assert isinstance(self.logFileUnlocked, LogFileStateChanged)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileUnlocked.set_target_from_file, self.logFileUnlocked.set_target_from_instance):
            self.logFileUnlocked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.logFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.logFileUnlocked.targetLogIsValid == True
            assert self.logFileUnlocked.targetLogEntryCount == 2
            assert self.logFileUnlocked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileUnlocked.targetLogIsValid == False
            assert self.logFileUnlocked.targetLogEntryCount == 2
            assert self.logFileUnlocked.targetLogDamagedLineCount == 1

            checksum = self.logFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.logFileUnlocked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileUnlocked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileUnlocked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileUnlocked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileUnlocked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileUnlocked, attrName, newValue)
            assert getattr(self.logFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileUnlocked, attrName, badValue)

            assert getattr(self.logFileUnlocked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileUnlocked, attrName)
            assert getattr(self.logFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.logFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.logFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.logFileUnlocked.check_attributes_conformity() == False
            assert self.logFileUnlocked.to_dict() == {}
            assert str(self.logFileUnlocked) == "class not conform"

            setattr(self.logFileUnlocked, f"_{attrName}", goodValue)
            assert self.logFileUnlocked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileUnlocked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileUnlocked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileUnlocked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileUnlocked.to_dict()
        checksum = self.logFileUnlocked.checksum

        assert self.logFileUnlocked.update("not_a_dict") == False
        assert self.logFileUnlocked.update({"unknownKey": 1}) == False
        assert self.logFileUnlocked.from_dict("not_a_dict") == False
        assert self.logFileUnlocked.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileUnlocked.checksum == checksum

        with mock.patch.object(FileUnlocked, "to_dict", return_value=False):
            assert self.logFileUnlocked.to_dict() == {}
        with mock.patch.object(FileUnlocked, "from_dict", return_value=False):
            assert self.logFileUnlocked.from_dict(data) == False
        with mock.patch.object(FileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.logFileUnlocked.check_attributes_conformity() == False

        self.logFileUnlocked.lock()
        assert self.logFileUnlocked.update({"targetLogIsValid": False}) == False
        assert self.logFileUnlocked.from_dict(data) == False