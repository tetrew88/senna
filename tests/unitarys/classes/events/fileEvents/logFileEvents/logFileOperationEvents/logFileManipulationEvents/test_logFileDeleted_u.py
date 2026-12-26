"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileDeleted import *

class Test_logFileDeleted_u(unittest.TestCase):
    """
        testing class of the LogFileDeleted

            attribute:
                logFileDeleted: class to test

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
        self.logFileDeleted = LogFileDeleted(
            id=1,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileManipulationEvent",
            event="log file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileDeleted, LogFileDeleted)
        assert isinstance(self.logFileDeleted, FileManipulationEvent)
        assert isinstance(self.logFileDeleted, FileOperationEvent)
        assert isinstance(self.logFileDeleted, LogFileEvent)
        assert isinstance(self.logFileDeleted, ClassEvent)
        assert isinstance(self.logFileDeleted, Event)
        assert isinstance(self.logFileDeleted, MainClass)
        assert isinstance(self.logFileDeleted, Exception)

        assert self.logFileDeleted.id == 1
        assert self.logFileDeleted.targetFilePath == "data/report.log"
        assert self.logFileDeleted.fileAction == "delete"
        assert self.logFileDeleted.destinationPath == ""
        assert self.logFileDeleted.targetFileSize == 100
        assert self.logFileDeleted.targetFileName == "report.log"
        assert self.logFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileDeleted.targetId == 42
        assert self.logFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileDeleted.eventType == "logFileManipulationEvent"
        assert self.logFileDeleted.event == "log file deleted"
        assert self.logFileDeleted.classType == "LogFileDeleted"
        assert self.logFileDeleted.className == "LogFileDeleted"
        assert self.logFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileManipulationEvent"
        assert defaultEvt.event == "log file deleted"
        assert defaultEvt.classType == "LogFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileDeleted):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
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
            LogFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            LogFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            LogFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileDeleted.to_dict()
        createdEvent = LogFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileDeleted.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileDeleted.to_json()
        createdEvent = LogFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileDeleted.to_bytes()
        createdEvent = LogFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileDeleted.set_target_from_file, self.logFileDeleted.set_target_from_instance):
            self.logFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileDeleted.targetId == 55
            assert self.logFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.logFileDeleted.targetClassName == "CustomFile"
            assert self.logFileDeleted.targetClassId == 12
            assert self.logFileDeleted.targetClassCode == 0x120
            assert self.logFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.logFileDeleted.targetFilePath == sourceFile.filePath
            assert self.logFileDeleted.targetFileName == sourceFile.fileName
            assert self.logFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.logFileDeleted.lock()
        assert self.logFileDeleted.set_target_from_file(sourceFile) == False
        assert self.logFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileDeleted.update({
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
        assert self.logFileDeleted.targetFileSize == 88
        assert self.logFileDeleted.targetFilePath == "data/updated.log"
        assert self.logFileDeleted.targetFileName == "updated.log"
        assert self.logFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileDeleted.targetId == 43
        assert self.logFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileDeleted(
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="log file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of log file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file deleted event_identity",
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
                LogFileDeleted.__init_from_dict__(instance.to_dict()),
                LogFileDeleted.__init_from_json__(instance.to_json()),
                LogFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileDeleted, FileEvent)
        assert isinstance(self.logFileDeleted, FileOperationEvent)
        assert isinstance(self.logFileDeleted, FileManipulationEvent)
        assert isinstance(self.logFileDeleted, FileDeleted)
        assert isinstance(self.logFileDeleted, LogFileEvent)
        assert isinstance(self.logFileDeleted, LogFileOperationEvent)
        assert isinstance(self.logFileDeleted, LogFileManipulationEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileDeleted.set_target_from_file, self.logFileDeleted.set_target_from_instance):
            self.logFileDeleted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.logFileDeleted.targetFilePath == sourceFile.filePath
            assert self.logFileDeleted.targetLogIsValid == True
            assert self.logFileDeleted.targetLogEntryCount == 2
            assert self.logFileDeleted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileDeleted.targetLogIsValid == False
            assert self.logFileDeleted.targetLogEntryCount == 2
            assert self.logFileDeleted.targetLogDamagedLineCount == 1

            checksum = self.logFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.logFileDeleted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileDeleted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileDeleted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileDeleted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileDeleted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileDeleted, attrName, newValue)
            assert getattr(self.logFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileDeleted, attrName, badValue)

            assert getattr(self.logFileDeleted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileDeleted, attrName)
            assert getattr(self.logFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.logFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.logFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.logFileDeleted.check_attributes_conformity() == False
            assert self.logFileDeleted.to_dict() == {}
            assert str(self.logFileDeleted) == "class not conform"

            setattr(self.logFileDeleted, f"_{attrName}", goodValue)
            assert self.logFileDeleted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileDeleted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileDeleted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileDeleted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileDeleted.to_dict()
        checksum = self.logFileDeleted.checksum

        assert self.logFileDeleted.update("not_a_dict") == False
        assert self.logFileDeleted.update({"unknownKey": 1}) == False
        assert self.logFileDeleted.from_dict("not_a_dict") == False
        assert self.logFileDeleted.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileDeleted.checksum == checksum

        with mock.patch.object(FileDeleted, "to_dict", return_value=False):
            assert self.logFileDeleted.to_dict() == {}
        with mock.patch.object(FileDeleted, "from_dict", return_value=False):
            assert self.logFileDeleted.from_dict(data) == False
        with mock.patch.object(FileDeleted, "check_attributes_conformity", return_value=False):
            assert self.logFileDeleted.check_attributes_conformity() == False

        self.logFileDeleted.lock()
        assert self.logFileDeleted.update({"targetLogIsValid": False}) == False
        assert self.logFileDeleted.from_dict(data) == False