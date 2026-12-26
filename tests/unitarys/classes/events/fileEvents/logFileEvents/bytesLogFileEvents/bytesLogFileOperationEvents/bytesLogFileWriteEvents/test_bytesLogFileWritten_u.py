"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWritten import *

class Test_bytesLogFileWritten_u(unittest.TestCase):
    """
        testing class of the BytesLogFileWritten

            attribute:
                bytesLogFileWritten: class to test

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
        self.bytesLogFileWritten = BytesLogFileWritten(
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
            event="bytes log file written",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileWritten",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileWritten",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileWritten, BytesLogFileWritten)
        assert isinstance(self.bytesLogFileWritten, FileWriteEvent)
        assert isinstance(self.bytesLogFileWritten, FileOperationEvent)
        assert isinstance(self.bytesLogFileWritten, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileWritten, ClassEvent)
        assert isinstance(self.bytesLogFileWritten, Event)
        assert isinstance(self.bytesLogFileWritten, MainClass)
        assert isinstance(self.bytesLogFileWritten, Exception)

        assert self.bytesLogFileWritten.id == 1
        assert self.bytesLogFileWritten.targetFilePath == "data/report.log"
        assert self.bytesLogFileWritten.fileAction == "write"
        assert self.bytesLogFileWritten.targetFileSize == 100
        assert self.bytesLogFileWritten.targetFileName == "report.log"
        assert self.bytesLogFileWritten.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileWritten.targetId == 42
        assert self.bytesLogFileWritten.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileWritten.eventType == "bytesLogFileWriteEvent"
        assert self.bytesLogFileWritten.event == "bytes log file written"
        assert self.bytesLogFileWritten.classType == "BytesLogFileWritten"
        assert self.bytesLogFileWritten.className == "BytesLogFileWritten"
        assert self.bytesLogFileWritten.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileWritten(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "write"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileWriteEvent"
        assert defaultEvt.event == "bytes log file written"
        assert defaultEvt.classType == "BytesLogFileWritten"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileWritten):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            BytesLogFileWritten(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileWritten(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileWritten.to_dict()
        createdEvent = BytesLogFileWritten.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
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
            BytesLogFileWritten.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWritten.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileWritten.to_json()
        createdEvent = BytesLogFileWritten.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileWritten.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWritten.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileWritten.to_bytes()
        createdEvent = BytesLogFileWritten.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileWritten.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileWritten.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileWritten.set_target_from_file, self.bytesLogFileWritten.set_target_from_instance):
            self.bytesLogFileWritten.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWritten.targetId == 55
            assert self.bytesLogFileWritten.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWritten.targetClassName == "CustomFile"
            assert self.bytesLogFileWritten.targetClassId == 12
            assert self.bytesLogFileWritten.targetClassCode == 0x120
            assert self.bytesLogFileWritten.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileWritten.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWritten.targetFileName == sourceFile.fileName
            assert self.bytesLogFileWritten.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileWritten.lock()
        assert self.bytesLogFileWritten.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileWritten.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileWritten.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileWritten.update({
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
        assert self.bytesLogFileWritten.targetFileSize == 88
        assert self.bytesLogFileWritten.targetFilePath == "data/updated.log"
        assert self.bytesLogFileWritten.targetFileName == "updated.log"
        assert self.bytesLogFileWritten.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileWritten.targetId == 43
        assert self.bytesLogFileWritten.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileWritten(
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
            event="bytes log file written_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of bytes log file written event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file written event_identity",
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
                BytesLogFileWritten.__init_from_dict__(instance.to_dict()),
                BytesLogFileWritten.__init_from_json__(instance.to_json()),
                BytesLogFileWritten.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileWritten, FileEvent)
        assert isinstance(self.bytesLogFileWritten, FileOperationEvent)
        assert isinstance(self.bytesLogFileWritten, FileWriteEvent)
        assert isinstance(self.bytesLogFileWritten, FileWritten)
        assert isinstance(self.bytesLogFileWritten, BytesFileEvent)
        assert isinstance(self.bytesLogFileWritten, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileWritten, BytesFileWriteEvent)
        assert isinstance(self.bytesLogFileWritten, BytesFileWritten)
        assert isinstance(self.bytesLogFileWritten, LogFileEvent)
        assert isinstance(self.bytesLogFileWritten, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileWritten, LogFileWriteEvent)
        assert isinstance(self.bytesLogFileWritten, LogFileWritten)
        assert isinstance(self.bytesLogFileWritten, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileWritten, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileWritten, BytesLogFileWriteEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileWritten.set_target_from_file, self.bytesLogFileWritten.set_target_from_instance):
            self.bytesLogFileWritten.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWritten.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWritten.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWritten.targetBytesIsAnalyzed == True
            assert self.bytesLogFileWritten.targetBytesFormat == "png"
            assert self.bytesLogFileWritten.targetBytesIsBinary == True

            checksum = self.bytesLogFileWritten.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileWritten.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileWritten()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileWritten, attrName, newValue)
            assert getattr(self.bytesLogFileWritten, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileWritten, attrName, badValue)

            assert getattr(self.bytesLogFileWritten, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileWritten, attrName)
            assert getattr(self.bytesLogFileWritten, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileWritten, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileWritten, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileWritten.check_attributes_conformity() == False
            assert self.bytesLogFileWritten.to_dict() == {}
            assert str(self.bytesLogFileWritten) == "class not conform"

            setattr(self.bytesLogFileWritten, f"_{attrName}", goodValue)
            assert self.bytesLogFileWritten.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileWritten.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileWritten.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileWritten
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

        for setTarget in (self.bytesLogFileWritten.set_target_from_file, self.bytesLogFileWritten.set_target_from_instance):
            self.bytesLogFileWritten.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileWritten.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileWritten.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileWritten.targetLogIsValid == True
            assert self.bytesLogFileWritten.targetLogEntryCount == 2
            assert self.bytesLogFileWritten.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileWritten.targetLogIsValid == False
            assert self.bytesLogFileWritten.targetLogEntryCount == 2
            assert self.bytesLogFileWritten.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileWritten.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileWritten.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileWritten()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileWritten(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileWritten, attrName, newValue)
            assert getattr(self.bytesLogFileWritten, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileWritten, attrName, badValue)

            assert getattr(self.bytesLogFileWritten, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileWritten, attrName)
            assert getattr(self.bytesLogFileWritten, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileWritten, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileWritten, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileWritten.check_attributes_conformity() == False
            assert self.bytesLogFileWritten.to_dict() == {}
            assert str(self.bytesLogFileWritten) == "class not conform"

            setattr(self.bytesLogFileWritten, f"_{attrName}", goodValue)
            assert self.bytesLogFileWritten.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileWritten.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileWritten.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileWritten
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileWritten.to_dict()
        checksum = self.bytesLogFileWritten.checksum

        assert self.bytesLogFileWritten.update("not_a_dict") == False
        assert self.bytesLogFileWritten.update({"unknownKey": 1}) == False
        assert self.bytesLogFileWritten.from_dict("not_a_dict") == False
        assert self.bytesLogFileWritten.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileWritten.checksum == checksum

        with mock.patch.object(BytesFileWritten, "to_dict", return_value=False):
            assert self.bytesLogFileWritten.to_dict() == {}
        with mock.patch.object(BytesFileWritten, "from_dict", return_value=False):
            assert self.bytesLogFileWritten.from_dict(data) == False
        with mock.patch.object(BytesFileWritten, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileWritten.check_attributes_conformity() == False

        self.bytesLogFileWritten.lock()
        assert self.bytesLogFileWritten.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileWritten.from_dict(data) == False