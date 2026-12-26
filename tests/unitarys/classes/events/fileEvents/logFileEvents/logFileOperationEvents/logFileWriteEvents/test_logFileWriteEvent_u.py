"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWriteEvent import *

class Test_logFileWriteEvent_u(unittest.TestCase):
    """
        testing class of the LogFileWriteEvent

            attribute:
                logFileWriteEvent: class to test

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
        self.logFileWriteEvent = LogFileWriteEvent(
            id=1,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileWriteEvent",
            event="log file write event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileWriteEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileWriteEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileWriteEvent, LogFileWriteEvent)
        assert isinstance(self.logFileWriteEvent, FileOperationEvent)
        assert isinstance(self.logFileWriteEvent, LogFileEvent)
        assert isinstance(self.logFileWriteEvent, ClassEvent)
        assert isinstance(self.logFileWriteEvent, Event)
        assert isinstance(self.logFileWriteEvent, MainClass)
        assert isinstance(self.logFileWriteEvent, Exception)

        assert self.logFileWriteEvent.id == 1
        assert self.logFileWriteEvent.targetFilePath == "data/report.log"
        assert self.logFileWriteEvent.fileAction == "write"
        assert self.logFileWriteEvent.targetFileSize == 100
        assert self.logFileWriteEvent.targetFileName == "report.log"
        assert self.logFileWriteEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileWriteEvent.targetId == 42
        assert self.logFileWriteEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileWriteEvent.eventType == "logFileWriteEvent"
        assert self.logFileWriteEvent.event == "log file write event"
        assert self.logFileWriteEvent.classType == "LogFileWriteEvent"
        assert self.logFileWriteEvent.className == "LogFileWriteEvent"
        assert self.logFileWriteEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileWriteEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileWriteEvent"
        assert defaultEvt.event == "log file write event"
        assert defaultEvt.classType == "LogFileWriteEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileWriteEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileWriteEvent(fileAction=123)
        with self.assertRaises(TypeError):
            LogFileWriteEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileWriteEvent.to_dict()
        createdEvent = LogFileWriteEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileWriteEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileWriteEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileWriteEvent.to_json()
        createdEvent = LogFileWriteEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileWriteEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileWriteEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileWriteEvent.to_bytes()
        createdEvent = LogFileWriteEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileWriteEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileWriteEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileWriteEvent.set_target_from_file, self.logFileWriteEvent.set_target_from_instance):
            self.logFileWriteEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileWriteEvent.targetId == 55
            assert self.logFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileWriteEvent.targetClassName == "CustomFile"
            assert self.logFileWriteEvent.targetClassId == 12
            assert self.logFileWriteEvent.targetClassCode == 0x120
            assert self.logFileWriteEvent.targetFileSize == sourceFile.fileSize
            assert self.logFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.logFileWriteEvent.targetFileName == sourceFile.fileName
            assert self.logFileWriteEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.logFileWriteEvent.lock()
        assert self.logFileWriteEvent.set_target_from_file(sourceFile) == False
        assert self.logFileWriteEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileWriteEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileWriteEvent.update({
            "targetFileSize": 88,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.logFileWriteEvent.targetFileSize == 88
        assert self.logFileWriteEvent.targetFilePath == "data/updated.log"
        assert self.logFileWriteEvent.targetFileName == "updated.log"
        assert self.logFileWriteEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileWriteEvent.targetId == 43
        assert self.logFileWriteEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileWriteEvent(
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="log file write event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWriteEvent_identity",
            description="instance of log file write event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file write event_identity",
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
                LogFileWriteEvent.__init_from_dict__(instance.to_dict()),
                LogFileWriteEvent.__init_from_json__(instance.to_json()),
                LogFileWriteEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileWriteEvent, FileEvent)
        assert isinstance(self.logFileWriteEvent, FileOperationEvent)
        assert isinstance(self.logFileWriteEvent, FileWriteEvent)
        assert isinstance(self.logFileWriteEvent, LogFileEvent)
        assert isinstance(self.logFileWriteEvent, LogFileOperationEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileWriteEvent.set_target_from_file, self.logFileWriteEvent.set_target_from_instance):
            self.logFileWriteEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.logFileWriteEvent.targetLogIsValid == True
            assert self.logFileWriteEvent.targetLogEntryCount == 2
            assert self.logFileWriteEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileWriteEvent.targetLogIsValid == False
            assert self.logFileWriteEvent.targetLogEntryCount == 2
            assert self.logFileWriteEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileWriteEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileWriteEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileWriteEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileWriteEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileWriteEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileWriteEvent, attrName, newValue)
            assert getattr(self.logFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileWriteEvent, attrName, badValue)

            assert getattr(self.logFileWriteEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileWriteEvent, attrName)
            assert getattr(self.logFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileWriteEvent.check_attributes_conformity() == False
            assert self.logFileWriteEvent.to_dict() == {}
            assert str(self.logFileWriteEvent) == "class not conform"

            setattr(self.logFileWriteEvent, f"_{attrName}", goodValue)
            assert self.logFileWriteEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileWriteEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileWriteEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileWriteEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileWriteEvent.to_dict()
        checksum = self.logFileWriteEvent.checksum

        assert self.logFileWriteEvent.update("not_a_dict") == False
        assert self.logFileWriteEvent.update({"unknownKey": 1}) == False
        assert self.logFileWriteEvent.from_dict("not_a_dict") == False
        assert self.logFileWriteEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileWriteEvent.checksum == checksum

        with mock.patch.object(FileWriteEvent, "to_dict", return_value=False):
            assert self.logFileWriteEvent.to_dict() == {}
        with mock.patch.object(FileWriteEvent, "from_dict", return_value=False):
            assert self.logFileWriteEvent.from_dict(data) == False
        with mock.patch.object(FileWriteEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileWriteEvent.check_attributes_conformity() == False

        self.logFileWriteEvent.lock()
        assert self.logFileWriteEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileWriteEvent.from_dict(data) == False