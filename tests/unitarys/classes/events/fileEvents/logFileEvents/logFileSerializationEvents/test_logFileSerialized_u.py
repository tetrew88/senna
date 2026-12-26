"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerialized import *

class Test_logFileSerialized_u(unittest.TestCase):
    """
        testing class of the LogFileSerialized

            attribute:
                logFileSerialized: class to test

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
        self.logFileSerialized = LogFileSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="logFileSerialized",
            event="log file serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileSerialized, LogFileSerialized)
        assert isinstance(self.logFileSerialized, FileSerializationEvent)
        assert isinstance(self.logFileSerialized, ClassSerializationEvent)
        assert isinstance(self.logFileSerialized, LogFileEvent)
        assert isinstance(self.logFileSerialized, ClassEvent)
        assert isinstance(self.logFileSerialized, Event)
        assert isinstance(self.logFileSerialized, MainClass)
        assert isinstance(self.logFileSerialized, Exception)

        assert self.logFileSerialized.id == 1
        assert self.logFileSerialized.serializationFormat == "json"
        assert self.logFileSerialized.targetFilePath == "data/report.log"
        assert self.logFileSerialized.targetFileName == "report.log"
        assert self.logFileSerialized.targetFileSize == 100
        assert self.logFileSerialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileSerialized.targetId == 42
        assert self.logFileSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileSerialized.targetClassName == "TestTargetFile"
        assert self.logFileSerialized.targetClassId == 10
        assert self.logFileSerialized.targetClassCode == 0x100
        assert self.logFileSerialized.eventType == "logFileSerialized"
        assert self.logFileSerialized.event == "log file serialized"
        assert self.logFileSerialized.classType == "LogFileSerialized"
        assert self.logFileSerialized.className == "LogFileSerialized"
        assert self.logFileSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileSerialized = LogFileSerialized(readOnly=False)
        assert defaultFileSerialized.id == 0
        assert defaultFileSerialized.serializationFormat == "json"
        assert defaultFileSerialized.targetId == 0
        assert defaultFileSerialized.targetClassUuid == ""
        assert defaultFileSerialized.eventType == "logFileSerializationEvent"
        assert defaultFileSerialized.event == "log file serialized"
        assert defaultFileSerialized.classType == "LogFileSerialized"
        assert defaultFileSerialized.className == "LogFileSerialized"
        assert defaultFileSerialized.isConform == True

        with self.assertRaises(LogFileSerialized):
            raise defaultFileSerialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(LogFileEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassEvent):
            raise defaultFileSerialized
        with self.assertRaises(Event):
            raise defaultFileSerialized

        with self.assertRaises(TypeError):
            LogFileSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            LogFileSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileSerialized.to_dict()
        createdEvent = LogFileSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileSerialized.to_json()
        createdEvent = LogFileSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.logFileSerialized.id
        assert createdEvent.serializationFormat == self.logFileSerialized.serializationFormat
        assert createdEvent.targetId == self.logFileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileSerialized.to_bytes()
        createdEvent = LogFileSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.logFileSerialized.id
        assert createdEvent.serializationFormat == self.logFileSerialized.serializationFormat
        assert createdEvent.targetId == self.logFileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileSerialized.set_target_from_file, self.logFileSerialized.set_target_from_instance):
            self.logFileSerialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileSerialized.targetId == 55
            assert self.logFileSerialized.targetClassUuid == sourceFile.uuid
            assert self.logFileSerialized.targetClassName == "CustomFile"
            assert self.logFileSerialized.targetClassId == 12
            assert self.logFileSerialized.targetClassCode == 0x120
            assert self.logFileSerialized.targetFilePath == sourceFile.filePath
            assert self.logFileSerialized.targetFileName == sourceFile.fileName
            assert self.logFileSerialized.targetFileSize == sourceFile.fileSize
            assert self.logFileSerialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileSerialized.targetId == 55
            assert self.logFileSerialized.targetFileSize == sourceFile.fileSize

        self.logFileSerialized.lock()
        assert self.logFileSerialized.set_target_from_file(sourceFile) == False
        assert self.logFileSerialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileSerialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileSerialized.update({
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
        assert self.logFileSerialized.targetFilePath == "data/updated.log"
        assert self.logFileSerialized.targetFileName == "updated.log"
        assert self.logFileSerialized.targetFileSize == 88
        assert self.logFileSerialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileSerialized.targetId == 43
        assert self.logFileSerialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileSerialized(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="log file serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerialized_identity",
            description="instance of log file serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file serialized event_identity",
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
                LogFileSerialized.__init_from_dict__(instance.to_dict()),
                LogFileSerialized.__init_from_json__(instance.to_json()),
                LogFileSerialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileSerialized, FileEvent)
        assert isinstance(self.logFileSerialized, FileSerializationEvent)
        assert isinstance(self.logFileSerialized, FileSerialized)
        assert isinstance(self.logFileSerialized, LogFileEvent)
        assert isinstance(self.logFileSerialized, LogFileSerializationEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileSerialized.set_target_from_file, self.logFileSerialized.set_target_from_instance):
            self.logFileSerialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileSerialized.targetClassUuid == sourceFile.uuid
            assert self.logFileSerialized.targetFilePath == sourceFile.filePath
            assert self.logFileSerialized.targetLogIsValid == True
            assert self.logFileSerialized.targetLogEntryCount == 2
            assert self.logFileSerialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileSerialized.targetLogIsValid == False
            assert self.logFileSerialized.targetLogEntryCount == 2
            assert self.logFileSerialized.targetLogDamagedLineCount == 1

            checksum = self.logFileSerialized.checksum
            assert setTarget(basicFile) == False
            assert self.logFileSerialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileSerialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileSerialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileSerialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileSerialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileSerialized, attrName, newValue)
            assert getattr(self.logFileSerialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileSerialized, attrName, badValue)

            assert getattr(self.logFileSerialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileSerialized, attrName)
            assert getattr(self.logFileSerialized, f"check_{attrName}_conformity")() == True

            setattr(self.logFileSerialized, f"_{attrName}", badValue)
            assert getattr(self.logFileSerialized, f"check_{attrName}_conformity")() == False
            assert self.logFileSerialized.check_attributes_conformity() == False
            assert self.logFileSerialized.to_dict() == {}
            assert str(self.logFileSerialized) == "class not conform"

            setattr(self.logFileSerialized, f"_{attrName}", goodValue)
            assert self.logFileSerialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileSerialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileSerialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileSerialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileSerialized.to_dict()
        checksum = self.logFileSerialized.checksum

        assert self.logFileSerialized.update("not_a_dict") == False
        assert self.logFileSerialized.update({"unknownKey": 1}) == False
        assert self.logFileSerialized.from_dict("not_a_dict") == False
        assert self.logFileSerialized.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileSerialized.checksum == checksum

        with mock.patch.object(FileSerialized, "to_dict", return_value=False):
            assert self.logFileSerialized.to_dict() == {}
        with mock.patch.object(FileSerialized, "from_dict", return_value=False):
            assert self.logFileSerialized.from_dict(data) == False
        with mock.patch.object(FileSerialized, "check_attributes_conformity", return_value=False):
            assert self.logFileSerialized.check_attributes_conformity() == False

        self.logFileSerialized.lock()
        assert self.logFileSerialized.update({"targetLogIsValid": False}) == False
        assert self.logFileSerialized.from_dict(data) == False