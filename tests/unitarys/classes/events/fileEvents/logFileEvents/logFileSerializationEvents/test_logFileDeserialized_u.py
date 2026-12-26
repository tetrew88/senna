"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileDeserialized import *

class Test_logFileDeserialized_u(unittest.TestCase):
    """
        testing class of the LogFileDeserialized

            attribute:
                logFileDeserialized: class to test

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
        self.logFileDeserialized = LogFileDeserialized(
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
            eventType="logFileDeserialized",
            event="log file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileDeserialized, LogFileDeserialized)
        assert isinstance(self.logFileDeserialized, FileSerializationEvent)
        assert isinstance(self.logFileDeserialized, ClassSerializationEvent)
        assert isinstance(self.logFileDeserialized, LogFileEvent)
        assert isinstance(self.logFileDeserialized, ClassEvent)
        assert isinstance(self.logFileDeserialized, Event)
        assert isinstance(self.logFileDeserialized, MainClass)
        assert isinstance(self.logFileDeserialized, Exception)

        assert self.logFileDeserialized.id == 1
        assert self.logFileDeserialized.serializationFormat == "json"
        assert self.logFileDeserialized.targetFilePath == "data/report.log"
        assert self.logFileDeserialized.targetFileName == "report.log"
        assert self.logFileDeserialized.targetFileSize == 100
        assert self.logFileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileDeserialized.targetId == 42
        assert self.logFileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileDeserialized.targetClassName == "TestTargetFile"
        assert self.logFileDeserialized.targetClassId == 10
        assert self.logFileDeserialized.targetClassCode == 0x100
        assert self.logFileDeserialized.eventType == "logFileDeserialized"
        assert self.logFileDeserialized.event == "log file deserialized"
        assert self.logFileDeserialized.classType == "LogFileDeserialized"
        assert self.logFileDeserialized.className == "LogFileDeserialized"
        assert self.logFileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = LogFileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "logFileSerializationEvent"
        assert defaultFileDeserialized.event == "log file deserialized"
        assert defaultFileDeserialized.classType == "LogFileDeserialized"
        assert defaultFileDeserialized.className == "LogFileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(LogFileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(LogFileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            LogFileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            LogFileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileDeserialized.to_dict()
        createdEvent = LogFileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileDeserialized.to_json()
        createdEvent = LogFileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.logFileDeserialized.id
        assert createdEvent.serializationFormat == self.logFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.logFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileDeserialized.to_bytes()
        createdEvent = LogFileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.logFileDeserialized.id
        assert createdEvent.serializationFormat == self.logFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.logFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileDeserialized.set_target_from_file, self.logFileDeserialized.set_target_from_instance):
            self.logFileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileDeserialized.targetId == 55
            assert self.logFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.logFileDeserialized.targetClassName == "CustomFile"
            assert self.logFileDeserialized.targetClassId == 12
            assert self.logFileDeserialized.targetClassCode == 0x120
            assert self.logFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.logFileDeserialized.targetFileName == sourceFile.fileName
            assert self.logFileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.logFileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileDeserialized.targetId == 55
            assert self.logFileDeserialized.targetFileSize == sourceFile.fileSize

        self.logFileDeserialized.lock()
        assert self.logFileDeserialized.set_target_from_file(sourceFile) == False
        assert self.logFileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileDeserialized.update({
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
        assert self.logFileDeserialized.targetFilePath == "data/updated.log"
        assert self.logFileDeserialized.targetFileName == "updated.log"
        assert self.logFileDeserialized.targetFileSize == 88
        assert self.logFileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileDeserialized.targetId == 43
        assert self.logFileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileDeserialized(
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
            event="log file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of log file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file deserialized event_identity",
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
                LogFileDeserialized.__init_from_dict__(instance.to_dict()),
                LogFileDeserialized.__init_from_json__(instance.to_json()),
                LogFileDeserialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileDeserialized, FileEvent)
        assert isinstance(self.logFileDeserialized, FileSerializationEvent)
        assert isinstance(self.logFileDeserialized, FileDeserialized)
        assert isinstance(self.logFileDeserialized, LogFileEvent)
        assert isinstance(self.logFileDeserialized, LogFileSerializationEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileDeserialized.set_target_from_file, self.logFileDeserialized.set_target_from_instance):
            self.logFileDeserialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.logFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.logFileDeserialized.targetLogIsValid == True
            assert self.logFileDeserialized.targetLogEntryCount == 2
            assert self.logFileDeserialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileDeserialized.targetLogIsValid == False
            assert self.logFileDeserialized.targetLogEntryCount == 2
            assert self.logFileDeserialized.targetLogDamagedLineCount == 1

            checksum = self.logFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.logFileDeserialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileDeserialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileDeserialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileDeserialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileDeserialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileDeserialized, attrName, newValue)
            assert getattr(self.logFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileDeserialized, attrName, badValue)

            assert getattr(self.logFileDeserialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileDeserialized, attrName)
            assert getattr(self.logFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.logFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.logFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.logFileDeserialized.check_attributes_conformity() == False
            assert self.logFileDeserialized.to_dict() == {}
            assert str(self.logFileDeserialized) == "class not conform"

            setattr(self.logFileDeserialized, f"_{attrName}", goodValue)
            assert self.logFileDeserialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileDeserialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileDeserialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileDeserialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileDeserialized.to_dict()
        checksum = self.logFileDeserialized.checksum

        assert self.logFileDeserialized.update("not_a_dict") == False
        assert self.logFileDeserialized.update({"unknownKey": 1}) == False
        assert self.logFileDeserialized.from_dict("not_a_dict") == False
        assert self.logFileDeserialized.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileDeserialized.checksum == checksum

        with mock.patch.object(FileDeserialized, "to_dict", return_value=False):
            assert self.logFileDeserialized.to_dict() == {}
        with mock.patch.object(FileDeserialized, "from_dict", return_value=False):
            assert self.logFileDeserialized.from_dict(data) == False
        with mock.patch.object(FileDeserialized, "check_attributes_conformity", return_value=False):
            assert self.logFileDeserialized.check_attributes_conformity() == False

        self.logFileDeserialized.lock()
        assert self.logFileDeserialized.update({"targetLogIsValid": False}) == False
        assert self.logFileDeserialized.from_dict(data) == False