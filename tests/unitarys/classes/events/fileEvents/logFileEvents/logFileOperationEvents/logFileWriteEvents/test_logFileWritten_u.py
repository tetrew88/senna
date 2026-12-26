"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWritten import *

class Test_logFileWritten_u(unittest.TestCase):
    """
        testing class of the LogFileWritten

            attribute:
                logFileWritten: class to test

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
        self.logFileWritten = LogFileWritten(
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
            event="log file written",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileWritten",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileWritten",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileWritten, LogFileWritten)
        assert isinstance(self.logFileWritten, FileWriteEvent)
        assert isinstance(self.logFileWritten, FileOperationEvent)
        assert isinstance(self.logFileWritten, LogFileEvent)
        assert isinstance(self.logFileWritten, ClassEvent)
        assert isinstance(self.logFileWritten, Event)
        assert isinstance(self.logFileWritten, MainClass)
        assert isinstance(self.logFileWritten, Exception)

        assert self.logFileWritten.id == 1
        assert self.logFileWritten.targetFilePath == "data/report.log"
        assert self.logFileWritten.fileAction == "write"
        assert self.logFileWritten.targetFileSize == 100
        assert self.logFileWritten.targetFileName == "report.log"
        assert self.logFileWritten.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileWritten.targetId == 42
        assert self.logFileWritten.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileWritten.eventType == "logFileWriteEvent"
        assert self.logFileWritten.event == "log file written"
        assert self.logFileWritten.classType == "LogFileWritten"
        assert self.logFileWritten.className == "LogFileWritten"
        assert self.logFileWritten.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileWritten(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "write"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileWriteEvent"
        assert defaultEvt.event == "log file written"
        assert defaultEvt.classType == "LogFileWritten"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileWritten):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            LogFileWritten(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileWritten(fileAction=123)
        with self.assertRaises(TypeError):
            LogFileWritten(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileWritten.to_dict()
        createdEvent = LogFileWritten.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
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
            LogFileWritten.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileWritten.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileWritten.to_json()
        createdEvent = LogFileWritten.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileWritten.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileWritten.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileWritten.to_bytes()
        createdEvent = LogFileWritten.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileWritten.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileWritten.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileWritten.set_target_from_file, self.logFileWritten.set_target_from_instance):
            self.logFileWritten.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileWritten.targetId == 55
            assert self.logFileWritten.targetClassUuid == sourceFile.uuid
            assert self.logFileWritten.targetClassName == "CustomFile"
            assert self.logFileWritten.targetClassId == 12
            assert self.logFileWritten.targetClassCode == 0x120
            assert self.logFileWritten.targetFileSize == sourceFile.fileSize
            assert self.logFileWritten.targetFilePath == sourceFile.filePath
            assert self.logFileWritten.targetFileName == sourceFile.fileName
            assert self.logFileWritten.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.logFileWritten.lock()
        assert self.logFileWritten.set_target_from_file(sourceFile) == False
        assert self.logFileWritten.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileWritten.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileWritten.update({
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
        assert self.logFileWritten.targetFileSize == 88
        assert self.logFileWritten.targetFilePath == "data/updated.log"
        assert self.logFileWritten.targetFileName == "updated.log"
        assert self.logFileWritten.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileWritten.targetId == 43
        assert self.logFileWritten.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileWritten(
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
            event="log file written_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of log file written event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file written event_identity",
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
                LogFileWritten.__init_from_dict__(instance.to_dict()),
                LogFileWritten.__init_from_json__(instance.to_json()),
                LogFileWritten.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileWritten, FileEvent)
        assert isinstance(self.logFileWritten, FileOperationEvent)
        assert isinstance(self.logFileWritten, FileWriteEvent)
        assert isinstance(self.logFileWritten, FileWritten)
        assert isinstance(self.logFileWritten, LogFileEvent)
        assert isinstance(self.logFileWritten, LogFileOperationEvent)
        assert isinstance(self.logFileWritten, LogFileWriteEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileWritten.set_target_from_file, self.logFileWritten.set_target_from_instance):
            self.logFileWritten.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileWritten.targetClassUuid == sourceFile.uuid
            assert self.logFileWritten.targetFilePath == sourceFile.filePath
            assert self.logFileWritten.targetLogIsValid == True
            assert self.logFileWritten.targetLogEntryCount == 2
            assert self.logFileWritten.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileWritten.targetLogIsValid == False
            assert self.logFileWritten.targetLogEntryCount == 2
            assert self.logFileWritten.targetLogDamagedLineCount == 1

            checksum = self.logFileWritten.checksum
            assert setTarget(basicFile) == False
            assert self.logFileWritten.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileWritten()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileWritten(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileWritten(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileWritten(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileWritten, attrName, newValue)
            assert getattr(self.logFileWritten, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileWritten, attrName, badValue)

            assert getattr(self.logFileWritten, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileWritten, attrName)
            assert getattr(self.logFileWritten, f"check_{attrName}_conformity")() == True

            setattr(self.logFileWritten, f"_{attrName}", badValue)
            assert getattr(self.logFileWritten, f"check_{attrName}_conformity")() == False
            assert self.logFileWritten.check_attributes_conformity() == False
            assert self.logFileWritten.to_dict() == {}
            assert str(self.logFileWritten) == "class not conform"

            setattr(self.logFileWritten, f"_{attrName}", goodValue)
            assert self.logFileWritten.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileWritten.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileWritten.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileWritten
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileWritten.to_dict()
        checksum = self.logFileWritten.checksum

        assert self.logFileWritten.update("not_a_dict") == False
        assert self.logFileWritten.update({"unknownKey": 1}) == False
        assert self.logFileWritten.from_dict("not_a_dict") == False
        assert self.logFileWritten.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileWritten.checksum == checksum

        with mock.patch.object(FileWritten, "to_dict", return_value=False):
            assert self.logFileWritten.to_dict() == {}
        with mock.patch.object(FileWritten, "from_dict", return_value=False):
            assert self.logFileWritten.from_dict(data) == False
        with mock.patch.object(FileWritten, "check_attributes_conformity", return_value=False):
            assert self.logFileWritten.check_attributes_conformity() == False

        self.logFileWritten.lock()
        assert self.logFileWritten.update({"targetLogIsValid": False}) == False
        assert self.logFileWritten.from_dict(data) == False