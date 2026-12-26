"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWriteEvent import *

class Test_bytesLogFileWriteEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileWriteEvent

            attribute:
                bytesLogFileWriteEvent: class to test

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
        self.bytesLogFileWriteEvent = BytesLogFileWriteEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileWriteEvent",
            event="bytes log file write event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileWriteEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileWriteEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileWriteEvent, BytesLogFileWriteEvent)
        assert isinstance(self.bytesLogFileWriteEvent, FileOperationEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileWriteEvent, ClassEvent)
        assert isinstance(self.bytesLogFileWriteEvent, Event)
        assert isinstance(self.bytesLogFileWriteEvent, MainClass)
        assert isinstance(self.bytesLogFileWriteEvent, Exception)

        assert self.bytesLogFileWriteEvent.id == 1
        assert self.bytesLogFileWriteEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileWriteEvent.fileAction == "write"
        assert self.bytesLogFileWriteEvent.targetFileSize == 100
        assert self.bytesLogFileWriteEvent.targetFileName == "report.log"
        assert self.bytesLogFileWriteEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileWriteEvent.targetId == 42
        assert self.bytesLogFileWriteEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileWriteEvent.eventType == "bytesLogFileWriteEvent"
        assert self.bytesLogFileWriteEvent.event == "bytes log file write event"
        assert self.bytesLogFileWriteEvent.classType == "BytesLogFileWriteEvent"
        assert self.bytesLogFileWriteEvent.className == "BytesLogFileWriteEvent"
        assert self.bytesLogFileWriteEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileWriteEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileWriteEvent"
        assert defaultEvt.event == "bytes log file write event"
        assert defaultEvt.classType == "BytesLogFileWriteEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileWriteEvent.to_dict()
        createdEvent = BytesLogFileWriteEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWriteEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileWriteEvent.to_json()
        createdEvent = BytesLogFileWriteEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWriteEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileWriteEvent.to_bytes()
        createdEvent = BytesLogFileWriteEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWriteEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileWriteEvent.set_target_from_file, self.bytesLogFileWriteEvent.set_target_from_instance):
            self.bytesLogFileWriteEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWriteEvent.targetId == 55
            assert self.bytesLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWriteEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileWriteEvent.targetClassId == 12
            assert self.bytesLogFileWriteEvent.targetClassCode == 0x120
            assert self.bytesLogFileWriteEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWriteEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileWriteEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileWriteEvent.lock()
        assert self.bytesLogFileWriteEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileWriteEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileWriteEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileWriteEvent.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileWriteEvent.targetFileSize == 88
        assert self.bytesLogFileWriteEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileWriteEvent.targetFileName == "updated.log"
        assert self.bytesLogFileWriteEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileWriteEvent.targetId == 43
        assert self.bytesLogFileWriteEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileWriteEvent(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes log file write event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWriteEvent_identity",
            description="instance of bytes log file write event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file write event_identity",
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
                BytesLogFileWriteEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileWriteEvent.__init_from_json__(instance.to_json()),
                BytesLogFileWriteEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileWriteEvent, FileEvent)
        assert isinstance(self.bytesLogFileWriteEvent, FileOperationEvent)
        assert isinstance(self.bytesLogFileWriteEvent, FileWriteEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesFileWriteEvent)
        assert isinstance(self.bytesLogFileWriteEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileWriteEvent, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileWriteEvent, LogFileWriteEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileWriteEvent, BytesLogFileOperationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileWriteEvent.set_target_from_file, self.bytesLogFileWriteEvent.set_target_from_instance):
            self.bytesLogFileWriteEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWriteEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileWriteEvent.targetBytesFormat == "png"
            assert self.bytesLogFileWriteEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileWriteEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileWriteEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileWriteEvent, attrName, newValue)
            assert getattr(self.bytesLogFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileWriteEvent, attrName, badValue)

            assert getattr(self.bytesLogFileWriteEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileWriteEvent, attrName)
            assert getattr(self.bytesLogFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileWriteEvent.check_attributes_conformity() == False
            assert self.bytesLogFileWriteEvent.to_dict() == {}
            assert str(self.bytesLogFileWriteEvent) == "class not conform"

            setattr(self.bytesLogFileWriteEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileWriteEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileWriteEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileWriteEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileWriteEvent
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

        for setTarget in (self.bytesLogFileWriteEvent.set_target_from_file, self.bytesLogFileWriteEvent.set_target_from_instance):
            self.bytesLogFileWriteEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWriteEvent.targetLogIsValid == True
            assert self.bytesLogFileWriteEvent.targetLogEntryCount == 2
            assert self.bytesLogFileWriteEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileWriteEvent.targetLogIsValid == False
            assert self.bytesLogFileWriteEvent.targetLogEntryCount == 2
            assert self.bytesLogFileWriteEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileWriteEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileWriteEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileWriteEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileWriteEvent, attrName, newValue)
            assert getattr(self.bytesLogFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileWriteEvent, attrName, badValue)

            assert getattr(self.bytesLogFileWriteEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileWriteEvent, attrName)
            assert getattr(self.bytesLogFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileWriteEvent.check_attributes_conformity() == False
            assert self.bytesLogFileWriteEvent.to_dict() == {}
            assert str(self.bytesLogFileWriteEvent) == "class not conform"

            setattr(self.bytesLogFileWriteEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileWriteEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileWriteEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileWriteEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileWriteEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileWriteEvent.to_dict()
        checksum = self.bytesLogFileWriteEvent.checksum

        assert self.bytesLogFileWriteEvent.update("not_a_dict") == False
        assert self.bytesLogFileWriteEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileWriteEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileWriteEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileWriteEvent.checksum == checksum

        with mock.patch.object(BytesFileWriteEvent, "to_dict", return_value=False):
            assert self.bytesLogFileWriteEvent.to_dict() == {}
        with mock.patch.object(BytesFileWriteEvent, "from_dict", return_value=False):
            assert self.bytesLogFileWriteEvent.from_dict(data) == False
        with mock.patch.object(BytesFileWriteEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileWriteEvent.check_attributes_conformity() == False

        self.bytesLogFileWriteEvent.lock()
        assert self.bytesLogFileWriteEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileWriteEvent.from_dict(data) == False