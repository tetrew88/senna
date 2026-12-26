"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveResetted import *

class Test_logFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the LogFileTimeToLiveResetted

            attribute:
                logFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileTimeToLiveResetted = LogFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="log file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileTimeToLiveResetted, LogFileTimeToLiveResetted)
        assert isinstance(self.logFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.logFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.logFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.logFileTimeToLiveResetted, LogFileEvent)
        assert isinstance(self.logFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.logFileTimeToLiveResetted, Event)
        assert isinstance(self.logFileTimeToLiveResetted, MainClass)
        assert isinstance(self.logFileTimeToLiveResetted, Exception)

        assert self.logFileTimeToLiveResetted.id == 1
        assert self.logFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.logFileTimeToLiveResetted.newTimeToLive == 120
        assert self.logFileTimeToLiveResetted.targetFilePath == "data/report.log"
        assert self.logFileTimeToLiveResetted.targetFileName == "report.log"
        assert self.logFileTimeToLiveResetted.targetFileSize == 100
        assert self.logFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileTimeToLiveResetted.targetId == 42
        assert self.logFileTimeToLiveResetted.eventType == "logFileLifeCycleEvent"
        assert self.logFileTimeToLiveResetted.event == "log file time to live resetted"
        assert self.logFileTimeToLiveResetted.classType == "LogFileTimeToLiveResetted"
        assert self.logFileTimeToLiveResetted.className == "LogFileTimeToLiveResetted"
        assert self.logFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileLifeCycleEvent"
        assert defaultEvt.event == "log file time to live resetted"
        assert defaultEvt.classType == "LogFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileTimeToLiveResetted.to_dict()
        createdEvent = LogFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileTimeToLiveResetted.to_json()
        createdEvent = LogFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileTimeToLiveResetted.to_bytes()
        createdEvent = LogFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = LogFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.logFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.logFileTimeToLiveResetted.targetId == 77
        assert self.logFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.logFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.logFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.logFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.logFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.logFileTimeToLiveResetted._readOnly = True
        assert self.logFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.logFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileTimeToLiveResetted.set_target_from_file, self.logFileTimeToLiveResetted.set_target_from_instance):
            self.logFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileTimeToLiveResetted.targetId == 55
            assert self.logFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.logFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.logFileTimeToLiveResetted.targetClassId == 12
            assert self.logFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.logFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.logFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.logFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.logFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileTimeToLiveResetted.targetId == 55
            assert self.logFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.logFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.logFileTimeToLiveResetted.newTimeToLive == 3600

        self.logFileTimeToLiveResetted.lock()
        assert self.logFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.logFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileTimeToLiveResetted.update({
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
        assert self.logFileTimeToLiveResetted.targetFilePath == "data/updated.log"
        assert self.logFileTimeToLiveResetted.targetFileName == "updated.log"
        assert self.logFileTimeToLiveResetted.targetFileSize == 88
        assert self.logFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileTimeToLiveResetted.targetId == 43
        assert self.logFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="log file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of log file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file time to live resetted event_identity",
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
                LogFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                LogFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                LogFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.logFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.logFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.logFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.logFileTimeToLiveResetted, LogFileEvent)
        assert isinstance(self.logFileTimeToLiveResetted, LogFileLifeCycleEvent)
        assert isinstance(self.logFileTimeToLiveResetted, LogFileTimeToLiveUpdated)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileTimeToLiveResetted.set_target_from_file, self.logFileTimeToLiveResetted.set_target_from_instance):
            self.logFileTimeToLiveResetted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.logFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.logFileTimeToLiveResetted.targetLogIsValid == True
            assert self.logFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.logFileTimeToLiveResetted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileTimeToLiveResetted.targetLogIsValid == False
            assert self.logFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.logFileTimeToLiveResetted.targetLogDamagedLineCount == 1

            checksum = self.logFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.logFileTimeToLiveResetted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileTimeToLiveResetted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileTimeToLiveResetted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.logFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.logFileTimeToLiveResetted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileTimeToLiveResetted, attrName)
            assert getattr(self.logFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.logFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.logFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.logFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.logFileTimeToLiveResetted.to_dict() == {}
            assert str(self.logFileTimeToLiveResetted) == "class not conform"

            setattr(self.logFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.logFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileTimeToLiveResetted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileTimeToLiveResetted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileTimeToLiveResetted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileTimeToLiveResetted.to_dict()
        checksum = self.logFileTimeToLiveResetted.checksum

        assert self.logFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.logFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.logFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.logFileTimeToLiveResetted.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(FileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.logFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(FileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.logFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.logFileTimeToLiveResetted.check_attributes_conformity() == False

        self.logFileTimeToLiveResetted.lock()
        assert self.logFileTimeToLiveResetted.update({"targetLogIsValid": False}) == False
        assert self.logFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_json_file_with_timeToLive(self):
        assert self.logFileTimeToLiveResetted.set_target_from_file(LogFile(id=2, timeToLive=120)) == True
        assert self.logFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.logFileTimeToLiveResetted.newTimeToLive == 120