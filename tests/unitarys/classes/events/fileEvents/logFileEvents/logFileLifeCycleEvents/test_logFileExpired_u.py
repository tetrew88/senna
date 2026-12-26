"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileExpired import *

class Test_logFileExpired_u(unittest.TestCase):
    """
        testing class of the LogFileExpired

            attribute:
                logFileExpired: class to test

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
        self.logFileExpired = LogFileExpired(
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
            eventType="logFileExpired",
            event="log file expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileExpired, LogFileExpired)
        assert isinstance(self.logFileExpired, FileLifeCycleEvent)
        assert isinstance(self.logFileExpired, ClassLifeCycleEvent)
        assert isinstance(self.logFileExpired, LogFileEvent)
        assert isinstance(self.logFileExpired, ClassEvent)
        assert isinstance(self.logFileExpired, Event)
        assert isinstance(self.logFileExpired, MainClass)
        assert isinstance(self.logFileExpired, Exception)

        assert self.logFileExpired.id == 1
        assert self.logFileExpired.targetFilePath == "data/report.log"
        assert self.logFileExpired.targetFileName == "report.log"
        assert self.logFileExpired.targetFileSize == 100
        assert self.logFileExpired.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileExpired.targetId == 42
        assert self.logFileExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileExpired.targetClassName == "TestTargetFile"
        assert self.logFileExpired.targetClassId == 10
        assert self.logFileExpired.targetClassCode == 0x100
        assert self.logFileExpired.eventType == "logFileExpired"
        assert self.logFileExpired.event == "log file expired"
        assert self.logFileExpired.classType == "LogFileExpired"
        assert self.logFileExpired.className == "LogFileExpired"
        assert self.logFileExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileExpired = LogFileExpired(readOnly=False)
        assert defaultFileExpired.id == 0
        assert defaultFileExpired.targetId == 0
        assert defaultFileExpired.targetClassUuid == ""
        assert defaultFileExpired.eventType == "logFileLifeCycleEvent"
        assert defaultFileExpired.event == "log file expired"
        assert defaultFileExpired.classType == "LogFileExpired"
        assert defaultFileExpired.className == "LogFileExpired"
        assert defaultFileExpired.isConform == True

        with self.assertRaises(LogFileExpired):
            raise defaultFileExpired
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(LogFileEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassEvent):
            raise defaultFileExpired
        with self.assertRaises(Event):
            raise defaultFileExpired

        with self.assertRaises(TypeError):
            LogFileExpired(id="bad_int")
        with self.assertRaises(TypeError):
            LogFileExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            LogFileExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileExpired.to_dict()
        createdEvent = LogFileExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileExpired.to_json()
        createdEvent = LogFileExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileExpired.id
        assert createdEvent.targetId == self.logFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileExpired.to_bytes()
        createdEvent = LogFileExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileExpired.id
        assert createdEvent.targetId == self.logFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileExpired.set_target_from_file, self.logFileExpired.set_target_from_instance):
            self.logFileExpired.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileExpired.targetId == 55
            assert self.logFileExpired.targetClassUuid == sourceFile.uuid
            assert self.logFileExpired.targetClassName == "CustomFile"
            assert self.logFileExpired.targetClassId == 12
            assert self.logFileExpired.targetClassCode == 0x120
            assert self.logFileExpired.targetFilePath == sourceFile.filePath
            assert self.logFileExpired.targetFileName == sourceFile.fileName
            assert self.logFileExpired.targetFileSize == sourceFile.fileSize
            assert self.logFileExpired.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileExpired.targetId == 55
            assert self.logFileExpired.targetFileSize == sourceFile.fileSize

        self.logFileExpired.lock()
        assert self.logFileExpired.set_target_from_file(sourceFile) == False
        assert self.logFileExpired.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileExpired.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileExpired.update({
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
        assert self.logFileExpired.targetFilePath == "data/updated.log"
        assert self.logFileExpired.targetFileName == "updated.log"
        assert self.logFileExpired.targetFileSize == 88
        assert self.logFileExpired.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileExpired.targetId == 43
        assert self.logFileExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileExpired(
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
            event="log file expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExpired_identity",
            description="instance of log file expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file expired event_identity",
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
                LogFileExpired.__init_from_dict__(instance.to_dict()),
                LogFileExpired.__init_from_json__(instance.to_json()),
                LogFileExpired.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileExpired, FileEvent)
        assert isinstance(self.logFileExpired, FileLifeCycleEvent)
        assert isinstance(self.logFileExpired, FileExpired)
        assert isinstance(self.logFileExpired, LogFileEvent)
        assert isinstance(self.logFileExpired, LogFileLifeCycleEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileExpired.set_target_from_file, self.logFileExpired.set_target_from_instance):
            self.logFileExpired.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileExpired.targetClassUuid == sourceFile.uuid
            assert self.logFileExpired.targetFilePath == sourceFile.filePath
            assert self.logFileExpired.targetLogIsValid == True
            assert self.logFileExpired.targetLogEntryCount == 2
            assert self.logFileExpired.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileExpired.targetLogIsValid == False
            assert self.logFileExpired.targetLogEntryCount == 2
            assert self.logFileExpired.targetLogDamagedLineCount == 1

            checksum = self.logFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.logFileExpired.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileExpired()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileExpired(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileExpired(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileExpired(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileExpired, attrName, newValue)
            assert getattr(self.logFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileExpired, attrName, badValue)

            assert getattr(self.logFileExpired, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileExpired, attrName)
            assert getattr(self.logFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.logFileExpired, f"_{attrName}", badValue)
            assert getattr(self.logFileExpired, f"check_{attrName}_conformity")() == False
            assert self.logFileExpired.check_attributes_conformity() == False
            assert self.logFileExpired.to_dict() == {}
            assert str(self.logFileExpired) == "class not conform"

            setattr(self.logFileExpired, f"_{attrName}", goodValue)
            assert self.logFileExpired.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileExpired.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileExpired.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileExpired
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileExpired.to_dict()
        checksum = self.logFileExpired.checksum

        assert self.logFileExpired.update("not_a_dict") == False
        assert self.logFileExpired.update({"unknownKey": 1}) == False
        assert self.logFileExpired.from_dict("not_a_dict") == False
        assert self.logFileExpired.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileExpired.checksum == checksum

        with mock.patch.object(FileExpired, "to_dict", return_value=False):
            assert self.logFileExpired.to_dict() == {}
        with mock.patch.object(FileExpired, "from_dict", return_value=False):
            assert self.logFileExpired.from_dict(data) == False
        with mock.patch.object(FileExpired, "check_attributes_conformity", return_value=False):
            assert self.logFileExpired.check_attributes_conformity() == False

        self.logFileExpired.lock()
        assert self.logFileExpired.update({"targetLogIsValid": False}) == False
        assert self.logFileExpired.from_dict(data) == False