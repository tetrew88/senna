"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileLifeCycleEvent import *

class Test_bytesLogFileLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileLifeCycleEvent

            attribute:
                bytesLogFileLifeCycleEvent: class to test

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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesLogFileLifeCycleEvent = BytesLogFileLifeCycleEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileLifeCycleEvent",
            event="bytes log file life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileLifeCycleEvent, BytesLogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, ClassEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, Event)
        assert isinstance(self.bytesLogFileLifeCycleEvent, MainClass)
        assert isinstance(self.bytesLogFileLifeCycleEvent, Exception)

        assert self.bytesLogFileLifeCycleEvent.id == 1
        assert self.bytesLogFileLifeCycleEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileLifeCycleEvent.targetFileName == "report.log"
        assert self.bytesLogFileLifeCycleEvent.targetFileSize == 100
        assert self.bytesLogFileLifeCycleEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileLifeCycleEvent.targetId == 42
        assert self.bytesLogFileLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileLifeCycleEvent.targetClassName == "TestTargetFile"
        assert self.bytesLogFileLifeCycleEvent.targetClassId == 10
        assert self.bytesLogFileLifeCycleEvent.targetClassCode == 0x100
        assert self.bytesLogFileLifeCycleEvent.eventType == "bytesLogFileLifeCycleEvent"
        assert self.bytesLogFileLifeCycleEvent.event == "bytes log file life cycle event"
        assert self.bytesLogFileLifeCycleEvent.classType == "BytesLogFileLifeCycleEvent"
        assert self.bytesLogFileLifeCycleEvent.className == "BytesLogFileLifeCycleEvent"
        assert self.bytesLogFileLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultEvent.event == "bytes log file life cycle event"
        assert defaultEvent.classType == "BytesLogFileLifeCycleEvent"
        assert defaultEvent.className == "BytesLogFileLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileLifeCycleEvent.to_dict()
        createdEvent = BytesLogFileLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileLifeCycleEvent.to_json()
        createdEvent = BytesLogFileLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.bytesLogFileLifeCycleEvent.id
        assert createdEvent.targetId == self.bytesLogFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileLifeCycleEvent.to_bytes()
        createdEvent = BytesLogFileLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.bytesLogFileLifeCycleEvent.id
        assert createdEvent.targetId == self.bytesLogFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileLifeCycleEvent.set_target_from_file, self.bytesLogFileLifeCycleEvent.set_target_from_instance):
            self.bytesLogFileLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleEvent.targetId == 55
            assert self.bytesLogFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileLifeCycleEvent.targetClassId == 12
            assert self.bytesLogFileLifeCycleEvent.targetClassCode == 0x120
            assert self.bytesLogFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileLifeCycleEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileLifeCycleEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileLifeCycleEvent.targetId == 55
            assert self.bytesLogFileLifeCycleEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileLifeCycleEvent.lock()
        assert self.bytesLogFileLifeCycleEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileLifeCycleEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileLifeCycleEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileLifeCycleEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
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
        assert self.bytesLogFileLifeCycleEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileLifeCycleEvent.targetFileName == "updated.log"
        assert self.bytesLogFileLifeCycleEvent.targetFileSize == 88
        assert self.bytesLogFileLifeCycleEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileLifeCycleEvent.targetId == 43
        assert self.bytesLogFileLifeCycleEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileLifeCycleEvent, attrName, new=badValue):
                assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == False
                assert self.bytesLogFileLifeCycleEvent.to_dict() == {}
                assert str(self.bytesLogFileLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileLifeCycleEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileLifeCycleEvent(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes log file life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLifeCycleEvent_identity",
            description="instance of bytes log file life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file life cycle event_identity",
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
                BytesLogFileLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileLifeCycleEvent.__init_from_json__(instance.to_json()),
                BytesLogFileLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileLifeCycleEvent, FileEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileLifeCycleEvent.set_target_from_file, self.bytesLogFileLifeCycleEvent.set_target_from_instance):
            self.bytesLogFileLifeCycleEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileLifeCycleEvent.targetBytesFormat == "png"
            assert self.bytesLogFileLifeCycleEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLifeCycleEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileLifeCycleEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.bytesLogFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.bytesLogFileLifeCycleEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileLifeCycleEvent, attrName)
            assert getattr(self.bytesLogFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.bytesLogFileLifeCycleEvent.to_dict() == {}
            assert str(self.bytesLogFileLifeCycleEvent) == "class not conform"

            setattr(self.bytesLogFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileLifeCycleEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileLifeCycleEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLifeCycleEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileLifeCycleEvent.set_target_from_file, self.bytesLogFileLifeCycleEvent.set_target_from_instance):
            self.bytesLogFileLifeCycleEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleEvent.targetLogIsValid == True
            assert self.bytesLogFileLifeCycleEvent.targetLogEntryCount == 2
            assert self.bytesLogFileLifeCycleEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileLifeCycleEvent.targetLogIsValid == False
            assert self.bytesLogFileLifeCycleEvent.targetLogEntryCount == 2
            assert self.bytesLogFileLifeCycleEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLifeCycleEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileLifeCycleEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.bytesLogFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.bytesLogFileLifeCycleEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileLifeCycleEvent, attrName)
            assert getattr(self.bytesLogFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.bytesLogFileLifeCycleEvent.to_dict() == {}
            assert str(self.bytesLogFileLifeCycleEvent) == "class not conform"

            setattr(self.bytesLogFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileLifeCycleEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileLifeCycleEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLifeCycleEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileLifeCycleEvent.to_dict()
        checksum = self.bytesLogFileLifeCycleEvent.checksum

        assert self.bytesLogFileLifeCycleEvent.update("not_a_dict") == False
        assert self.bytesLogFileLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileLifeCycleEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileLifeCycleEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLifeCycleEvent.checksum == checksum

        with mock.patch.object(BytesFileLifeCycleEvent, "to_dict", return_value=False):
            assert self.bytesLogFileLifeCycleEvent.to_dict() == {}
        with mock.patch.object(BytesFileLifeCycleEvent, "from_dict", return_value=False):
            assert self.bytesLogFileLifeCycleEvent.from_dict(data) == False
        with mock.patch.object(BytesFileLifeCycleEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileLifeCycleEvent.check_attributes_conformity() == False

        self.bytesLogFileLifeCycleEvent.lock()
        assert self.bytesLogFileLifeCycleEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLifeCycleEvent.from_dict(data) == False