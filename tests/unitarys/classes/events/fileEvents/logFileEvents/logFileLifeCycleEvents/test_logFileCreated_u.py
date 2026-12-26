"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCreated import *

class Test_logFileCreated_u(unittest.TestCase):
    """
        testing class of the LogFileCreated

            attribute:
                logFileCreated: class to test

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
        self.logFileCreated = LogFileCreated(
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
            eventType="logFileCreated",
            event="log file created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileCreated, LogFileCreated)
        assert isinstance(self.logFileCreated, FileLifeCycleEvent)
        assert isinstance(self.logFileCreated, ClassLifeCycleEvent)
        assert isinstance(self.logFileCreated, LogFileEvent)
        assert isinstance(self.logFileCreated, ClassEvent)
        assert isinstance(self.logFileCreated, Event)
        assert isinstance(self.logFileCreated, MainClass)
        assert isinstance(self.logFileCreated, Exception)

        assert self.logFileCreated.id == 1
        assert self.logFileCreated.targetFilePath == "data/report.log"
        assert self.logFileCreated.targetFileName == "report.log"
        assert self.logFileCreated.targetFileSize == 100
        assert self.logFileCreated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileCreated.targetId == 42
        assert self.logFileCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileCreated.targetClassName == "TestTargetFile"
        assert self.logFileCreated.targetClassId == 10
        assert self.logFileCreated.targetClassCode == 0x100
        assert self.logFileCreated.eventType == "logFileCreated"
        assert self.logFileCreated.event == "log file created"
        assert self.logFileCreated.classType == "LogFileCreated"
        assert self.logFileCreated.className == "LogFileCreated"
        assert self.logFileCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCreated = LogFileCreated(readOnly=False)
        assert defaultFileCreated.id == 0
        assert defaultFileCreated.targetId == 0
        assert defaultFileCreated.targetClassUuid == ""
        assert defaultFileCreated.eventType == "logFileLifeCycleEvent"
        assert defaultFileCreated.event == "log file created"
        assert defaultFileCreated.classType == "LogFileCreated"
        assert defaultFileCreated.className == "LogFileCreated"
        assert defaultFileCreated.isConform == True

        with self.assertRaises(LogFileCreated):
            raise defaultFileCreated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(LogFileEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassEvent):
            raise defaultFileCreated
        with self.assertRaises(Event):
            raise defaultFileCreated

        with self.assertRaises(TypeError):
            LogFileCreated(id="bad_int")
        with self.assertRaises(TypeError):
            LogFileCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            LogFileCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileCreated.to_dict()
        createdEvent = LogFileCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileCreated.to_json()
        createdEvent = LogFileCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileCreated.id
        assert createdEvent.targetId == self.logFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileCreated.to_bytes()
        createdEvent = LogFileCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileCreated.id
        assert createdEvent.targetId == self.logFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileCreated.set_target_from_file, self.logFileCreated.set_target_from_instance):
            self.logFileCreated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileCreated.targetId == 55
            assert self.logFileCreated.targetClassUuid == sourceFile.uuid
            assert self.logFileCreated.targetClassName == "CustomFile"
            assert self.logFileCreated.targetClassId == 12
            assert self.logFileCreated.targetClassCode == 0x120
            assert self.logFileCreated.targetFilePath == sourceFile.filePath
            assert self.logFileCreated.targetFileName == sourceFile.fileName
            assert self.logFileCreated.targetFileSize == sourceFile.fileSize
            assert self.logFileCreated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileCreated.targetId == 55
            assert self.logFileCreated.targetFileSize == sourceFile.fileSize

        self.logFileCreated.lock()
        assert self.logFileCreated.set_target_from_file(sourceFile) == False
        assert self.logFileCreated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileCreated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileCreated.update({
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
        assert self.logFileCreated.targetFilePath == "data/updated.log"
        assert self.logFileCreated.targetFileName == "updated.log"
        assert self.logFileCreated.targetFileSize == 88
        assert self.logFileCreated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileCreated.targetId == 43
        assert self.logFileCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileCreated(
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
            eventType="fileLifeCycleEvent_identity",
            event="log file created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCreated_identity",
            description="instance of log file created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file created event_identity",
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
                LogFileCreated.__init_from_dict__(instance.to_dict()),
                LogFileCreated.__init_from_json__(instance.to_json()),
                LogFileCreated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileCreated, FileEvent)
        assert isinstance(self.logFileCreated, FileLifeCycleEvent)
        assert isinstance(self.logFileCreated, FileCreated)
        assert isinstance(self.logFileCreated, LogFileEvent)
        assert isinstance(self.logFileCreated, LogFileLifeCycleEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileCreated.set_target_from_file, self.logFileCreated.set_target_from_instance):
            self.logFileCreated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileCreated.targetClassUuid == sourceFile.uuid
            assert self.logFileCreated.targetFilePath == sourceFile.filePath
            assert self.logFileCreated.targetLogIsValid == True
            assert self.logFileCreated.targetLogEntryCount == 2
            assert self.logFileCreated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileCreated.targetLogIsValid == False
            assert self.logFileCreated.targetLogEntryCount == 2
            assert self.logFileCreated.targetLogDamagedLineCount == 1

            checksum = self.logFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.logFileCreated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileCreated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileCreated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileCreated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileCreated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileCreated, attrName, newValue)
            assert getattr(self.logFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileCreated, attrName, badValue)

            assert getattr(self.logFileCreated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileCreated, attrName)
            assert getattr(self.logFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.logFileCreated, f"_{attrName}", badValue)
            assert getattr(self.logFileCreated, f"check_{attrName}_conformity")() == False
            assert self.logFileCreated.check_attributes_conformity() == False
            assert self.logFileCreated.to_dict() == {}
            assert str(self.logFileCreated) == "class not conform"

            setattr(self.logFileCreated, f"_{attrName}", goodValue)
            assert self.logFileCreated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileCreated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileCreated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileCreated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileCreated.to_dict()
        checksum = self.logFileCreated.checksum

        assert self.logFileCreated.update("not_a_dict") == False
        assert self.logFileCreated.update({"unknownKey": 1}) == False
        assert self.logFileCreated.from_dict("not_a_dict") == False
        assert self.logFileCreated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileCreated.checksum == checksum

        with mock.patch.object(FileCreated, "to_dict", return_value=False):
            assert self.logFileCreated.to_dict() == {}
        with mock.patch.object(FileCreated, "from_dict", return_value=False):
            assert self.logFileCreated.from_dict(data) == False
        with mock.patch.object(FileCreated, "check_attributes_conformity", return_value=False):
            assert self.logFileCreated.check_attributes_conformity() == False

        self.logFileCreated.lock()
        assert self.logFileCreated.update({"targetLogIsValid": False}) == False
        assert self.logFileCreated.from_dict(data) == False