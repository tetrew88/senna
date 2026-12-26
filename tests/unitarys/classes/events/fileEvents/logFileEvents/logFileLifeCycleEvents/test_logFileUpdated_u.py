"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileUpdated import *

class Test_logFileUpdated_u(unittest.TestCase):
    """
        testing class of the LogFileUpdated

            attribute:
                logFileUpdated: class to test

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
        self.logFileUpdated = LogFileUpdated(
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
            eventType="logFileLifeCycleEvent",
            event="log file updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileUpdated, LogFileUpdated)
        assert isinstance(self.logFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.logFileUpdated, ClassLifeCycleEvent)
        assert isinstance(self.logFileUpdated, LogFileEvent)
        assert isinstance(self.logFileUpdated, ClassEvent)
        assert isinstance(self.logFileUpdated, Event)
        assert isinstance(self.logFileUpdated, MainClass)
        assert isinstance(self.logFileUpdated, Exception)

        assert self.logFileUpdated.id == 1
        assert self.logFileUpdated.targetFilePath == "data/report.log"
        assert self.logFileUpdated.targetFileName == "report.log"
        assert self.logFileUpdated.targetFileSize == 100
        assert self.logFileUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileUpdated.targetId == 42
        assert self.logFileUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileUpdated.targetClassName == "TestTargetFile"
        assert self.logFileUpdated.targetClassId == 10
        assert self.logFileUpdated.targetClassCode == 0x100
        assert self.logFileUpdated.eventType == "logFileLifeCycleEvent"
        assert self.logFileUpdated.event == "log file updated"
        assert self.logFileUpdated.classType == "LogFileUpdated"
        assert self.logFileUpdated.className == "LogFileUpdated"
        assert self.logFileUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUpdated = LogFileUpdated(readOnly=False)
        assert defaultFileUpdated.id == 0
        assert defaultFileUpdated.targetId == 0
        assert defaultFileUpdated.targetClassUuid == ""
        assert defaultFileUpdated.eventType == "logFileLifeCycleEvent"
        assert defaultFileUpdated.event == "log file updated"
        assert defaultFileUpdated.classType == "LogFileUpdated"
        assert defaultFileUpdated.className == "LogFileUpdated"
        assert defaultFileUpdated.isConform == True

        with self.assertRaises(LogFileUpdated):
            raise defaultFileUpdated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(LogFileEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassEvent):
            raise defaultFileUpdated
        with self.assertRaises(Event):
            raise defaultFileUpdated

        with self.assertRaises(TypeError):
            LogFileUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            LogFileUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            LogFileUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileUpdated.to_dict()
        createdEvent = LogFileUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileUpdated.to_json()
        createdEvent = LogFileUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileUpdated.id
        assert createdEvent.targetId == self.logFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileUpdated.to_bytes()
        createdEvent = LogFileUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileUpdated.id
        assert createdEvent.targetId == self.logFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileUpdated.set_target_from_file, self.logFileUpdated.set_target_from_instance):
            self.logFileUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileUpdated.targetId == 55
            assert self.logFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileUpdated.targetClassName == "CustomFile"
            assert self.logFileUpdated.targetClassId == 12
            assert self.logFileUpdated.targetClassCode == 0x120
            assert self.logFileUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileUpdated.targetFileName == sourceFile.fileName
            assert self.logFileUpdated.targetFileSize == sourceFile.fileSize
            assert self.logFileUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileUpdated.targetId == 55
            assert self.logFileUpdated.targetFileSize == sourceFile.fileSize

        self.logFileUpdated.lock()
        assert self.logFileUpdated.set_target_from_file(sourceFile) == False
        assert self.logFileUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileUpdated.update({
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
        assert self.logFileUpdated.targetFilePath == "data/updated.log"
        assert self.logFileUpdated.targetFileName == "updated.log"
        assert self.logFileUpdated.targetFileSize == 88
        assert self.logFileUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileUpdated.targetId == 43
        assert self.logFileUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileUpdated(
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
            event="log file updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUpdated_identity",
            description="instance of log file updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file updated event_identity",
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
                LogFileUpdated.__init_from_dict__(instance.to_dict()),
                LogFileUpdated.__init_from_json__(instance.to_json()),
                LogFileUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileUpdated, FileEvent)
        assert isinstance(self.logFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.logFileUpdated, FileUpdated)
        assert isinstance(self.logFileUpdated, LogFileEvent)
        assert isinstance(self.logFileUpdated, LogFileLifeCycleEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileUpdated.set_target_from_file, self.logFileUpdated.set_target_from_instance):
            self.logFileUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileUpdated.targetLogIsValid == True
            assert self.logFileUpdated.targetLogEntryCount == 2
            assert self.logFileUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileUpdated.targetLogIsValid == False
            assert self.logFileUpdated.targetLogEntryCount == 2
            assert self.logFileUpdated.targetLogDamagedLineCount == 1

            checksum = self.logFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.logFileUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileUpdated, attrName, newValue)
            assert getattr(self.logFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileUpdated, attrName, badValue)

            assert getattr(self.logFileUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileUpdated, attrName)
            assert getattr(self.logFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.logFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.logFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.logFileUpdated.check_attributes_conformity() == False
            assert self.logFileUpdated.to_dict() == {}
            assert str(self.logFileUpdated) == "class not conform"

            setattr(self.logFileUpdated, f"_{attrName}", goodValue)
            assert self.logFileUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileUpdated.to_dict()
        checksum = self.logFileUpdated.checksum

        assert self.logFileUpdated.update("not_a_dict") == False
        assert self.logFileUpdated.update({"unknownKey": 1}) == False
        assert self.logFileUpdated.from_dict("not_a_dict") == False
        assert self.logFileUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileUpdated.checksum == checksum

        with mock.patch.object(FileUpdated, "to_dict", return_value=False):
            assert self.logFileUpdated.to_dict() == {}
        with mock.patch.object(FileUpdated, "from_dict", return_value=False):
            assert self.logFileUpdated.from_dict(data) == False
        with mock.patch.object(FileUpdated, "check_attributes_conformity", return_value=False):
            assert self.logFileUpdated.check_attributes_conformity() == False

        self.logFileUpdated.lock()
        assert self.logFileUpdated.update({"targetLogIsValid": False}) == False
        assert self.logFileUpdated.from_dict(data) == False