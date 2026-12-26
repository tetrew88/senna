"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileRegistered import *

class Test_logFileRegistered_u(unittest.TestCase):
    """
        testing class of the LogFileRegistered

            attribute:
                logFileRegistered: class to test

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
        self.logFileRegistered = LogFileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            eventType="logFileStorageEvent",
            event="log file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileRegistered, LogFileRegistered)
        assert isinstance(self.logFileRegistered, FileStorageEvent)
        assert isinstance(self.logFileRegistered, ClassStorageEvent)
        assert isinstance(self.logFileRegistered, LogFileEvent)
        assert isinstance(self.logFileRegistered, ClassEvent)
        assert isinstance(self.logFileRegistered, Event)
        assert isinstance(self.logFileRegistered, MainClass)
        assert isinstance(self.logFileRegistered, Exception)

        assert self.logFileRegistered.id == 1
        assert self.logFileRegistered.storageName == "memory_registry"
        assert self.logFileRegistered.storageAction == "register"
        assert self.logFileRegistered.targetFilePath == "data/report.log"
        assert self.logFileRegistered.targetFileName == "report.log"
        assert self.logFileRegistered.targetFileSize == 100
        assert self.logFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileRegistered.targetId == 42
        assert self.logFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileRegistered.eventType == "logFileStorageEvent"
        assert self.logFileRegistered.event == "log file registered"
        assert self.logFileRegistered.classType == "LogFileRegistered"
        assert self.logFileRegistered.className == "LogFileRegistered"
        assert self.logFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileStorageEvent"
        assert defaultEvt.event == "log file registered"
        assert defaultEvt.classType == "LogFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            LogFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            LogFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileRegistered.to_dict()
        createdEvent = LogFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileRegistered.to_json()
        createdEvent = LogFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileRegistered.to_bytes()
        createdEvent = LogFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileRegistered.set_target_from_file, self.logFileRegistered.set_target_from_instance):
            self.logFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileRegistered.targetId == 55
            assert self.logFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.logFileRegistered.targetClassName == "CustomFile"
            assert self.logFileRegistered.targetClassId == 12
            assert self.logFileRegistered.targetClassCode == 0x120
            assert self.logFileRegistered.targetFilePath == sourceFile.filePath
            assert self.logFileRegistered.targetFileName == sourceFile.fileName
            assert self.logFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.logFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileRegistered.targetId == 55
            assert self.logFileRegistered.targetFileSize == sourceFile.fileSize

        self.logFileRegistered.lock()
        assert self.logFileRegistered.set_target_from_file(sourceFile) == False
        assert self.logFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileRegistered.update({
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
        assert self.logFileRegistered.targetFilePath == "data/updated.log"
        assert self.logFileRegistered.targetFileName == "updated.log"
        assert self.logFileRegistered.targetFileSize == 88
        assert self.logFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileRegistered.targetId == 43
        assert self.logFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            eventType="fileStorageEvent_identity",
            event="log file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of log file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file registered event_identity",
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
                LogFileRegistered.__init_from_dict__(instance.to_dict()),
                LogFileRegistered.__init_from_json__(instance.to_json()),
                LogFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileRegistered, FileEvent)
        assert isinstance(self.logFileRegistered, FileStorageEvent)
        assert isinstance(self.logFileRegistered, FileRegistered)
        assert isinstance(self.logFileRegistered, LogFileEvent)
        assert isinstance(self.logFileRegistered, LogFileStorageEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileRegistered.set_target_from_file, self.logFileRegistered.set_target_from_instance):
            self.logFileRegistered.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.logFileRegistered.targetFilePath == sourceFile.filePath
            assert self.logFileRegistered.targetLogIsValid == True
            assert self.logFileRegistered.targetLogEntryCount == 2
            assert self.logFileRegistered.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileRegistered.targetLogIsValid == False
            assert self.logFileRegistered.targetLogEntryCount == 2
            assert self.logFileRegistered.targetLogDamagedLineCount == 1

            checksum = self.logFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.logFileRegistered.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileRegistered()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileRegistered(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileRegistered(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileRegistered(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileRegistered, attrName, newValue)
            assert getattr(self.logFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileRegistered, attrName, badValue)

            assert getattr(self.logFileRegistered, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileRegistered, attrName)
            assert getattr(self.logFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.logFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.logFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.logFileRegistered.check_attributes_conformity() == False
            assert self.logFileRegistered.to_dict() == {}
            assert str(self.logFileRegistered) == "class not conform"

            setattr(self.logFileRegistered, f"_{attrName}", goodValue)
            assert self.logFileRegistered.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileRegistered.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileRegistered.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileRegistered
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileRegistered.to_dict()
        checksum = self.logFileRegistered.checksum

        assert self.logFileRegistered.update("not_a_dict") == False
        assert self.logFileRegistered.update({"unknownKey": 1}) == False
        assert self.logFileRegistered.from_dict("not_a_dict") == False
        assert self.logFileRegistered.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileRegistered.checksum == checksum

        with mock.patch.object(FileRegistered, "to_dict", return_value=False):
            assert self.logFileRegistered.to_dict() == {}
        with mock.patch.object(FileRegistered, "from_dict", return_value=False):
            assert self.logFileRegistered.from_dict(data) == False
        with mock.patch.object(FileRegistered, "check_attributes_conformity", return_value=False):
            assert self.logFileRegistered.check_attributes_conformity() == False

        self.logFileRegistered.lock()
        assert self.logFileRegistered.update({"targetLogIsValid": False}) == False
        assert self.logFileRegistered.from_dict(data) == False