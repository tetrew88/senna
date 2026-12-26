"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileMoved import *

class Test_bytesLogFileMoved_u(unittest.TestCase):
    """
        testing class of the BytesLogFileMoved

            attribute:
                bytesLogFileMoved: class to test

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
        self.bytesLogFileMoved = BytesLogFileMoved(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="move",
            destinationPath="data/archive/report.log",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileManipulationEvent",
            event="bytes log file moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileMoved, BytesLogFileMoved)
        assert isinstance(self.bytesLogFileMoved, FileManipulationEvent)
        assert isinstance(self.bytesLogFileMoved, FileOperationEvent)
        assert isinstance(self.bytesLogFileMoved, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileMoved, ClassEvent)
        assert isinstance(self.bytesLogFileMoved, Event)
        assert isinstance(self.bytesLogFileMoved, MainClass)
        assert isinstance(self.bytesLogFileMoved, Exception)

        assert self.bytesLogFileMoved.id == 1
        assert self.bytesLogFileMoved.targetFilePath == "data/report.log"
        assert self.bytesLogFileMoved.fileAction == "move"
        assert self.bytesLogFileMoved.destinationPath == "data/archive/report.log"
        assert self.bytesLogFileMoved.targetFileSize == 100
        assert self.bytesLogFileMoved.targetFileName == "report.log"
        assert self.bytesLogFileMoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileMoved.targetId == 42
        assert self.bytesLogFileMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileMoved.eventType == "bytesLogFileManipulationEvent"
        assert self.bytesLogFileMoved.event == "bytes log file moved"
        assert self.bytesLogFileMoved.classType == "BytesLogFileMoved"
        assert self.bytesLogFileMoved.className == "BytesLogFileMoved"
        assert self.bytesLogFileMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileManipulationEvent"
        assert defaultEvt.event == "bytes log file moved"
        assert defaultEvt.classType == "BytesLogFileMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileMoved):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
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
            BytesLogFileMoved(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileMoved(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileMoved.to_dict()
        createdEvent = BytesLogFileMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMoved.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileMoved.to_json()
        createdEvent = BytesLogFileMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMoved.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileMoved.to_bytes()
        createdEvent = BytesLogFileMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMoved.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileMoved.set_target_from_file, self.bytesLogFileMoved.set_target_from_instance):
            self.bytesLogFileMoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMoved.targetId == 55
            assert self.bytesLogFileMoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMoved.targetClassName == "CustomFile"
            assert self.bytesLogFileMoved.targetClassId == 12
            assert self.bytesLogFileMoved.targetClassCode == 0x120
            assert self.bytesLogFileMoved.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileMoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMoved.targetFileName == sourceFile.fileName
            assert self.bytesLogFileMoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileMoved.lock()
        assert self.bytesLogFileMoved.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileMoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileMoved.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileMoved.update({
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
        assert self.bytesLogFileMoved.targetFileSize == 88
        assert self.bytesLogFileMoved.targetFilePath == "data/updated.log"
        assert self.bytesLogFileMoved.targetFileName == "updated.log"
        assert self.bytesLogFileMoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileMoved.targetId == 43
        assert self.bytesLogFileMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileMoved(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="bytes log file moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMoved_identity",
            description="instance of bytes log file moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file moved event_identity",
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
                BytesLogFileMoved.__init_from_dict__(instance.to_dict()),
                BytesLogFileMoved.__init_from_json__(instance.to_json()),
                BytesLogFileMoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileMoved, FileEvent)
        assert isinstance(self.bytesLogFileMoved, FileOperationEvent)
        assert isinstance(self.bytesLogFileMoved, FileManipulationEvent)
        assert isinstance(self.bytesLogFileMoved, FileMoved)
        assert isinstance(self.bytesLogFileMoved, BytesFileEvent)
        assert isinstance(self.bytesLogFileMoved, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileMoved, BytesFileManipulationEvent)
        assert isinstance(self.bytesLogFileMoved, BytesFileMoved)
        assert isinstance(self.bytesLogFileMoved, LogFileEvent)
        assert isinstance(self.bytesLogFileMoved, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileMoved, LogFileManipulationEvent)
        assert isinstance(self.bytesLogFileMoved, LogFileMoved)
        assert isinstance(self.bytesLogFileMoved, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileMoved, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileMoved, BytesLogFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileMoved.set_target_from_file, self.bytesLogFileMoved.set_target_from_instance):
            self.bytesLogFileMoved.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMoved.targetBytesIsAnalyzed == True
            assert self.bytesLogFileMoved.targetBytesFormat == "png"
            assert self.bytesLogFileMoved.targetBytesIsBinary == True

            checksum = self.bytesLogFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileMoved.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileMoved()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileMoved, attrName, newValue)
            assert getattr(self.bytesLogFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileMoved, attrName, badValue)

            assert getattr(self.bytesLogFileMoved, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileMoved, attrName)
            assert getattr(self.bytesLogFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileMoved, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileMoved, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileMoved.check_attributes_conformity() == False
            assert self.bytesLogFileMoved.to_dict() == {}
            assert str(self.bytesLogFileMoved) == "class not conform"

            setattr(self.bytesLogFileMoved, f"_{attrName}", goodValue)
            assert self.bytesLogFileMoved.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileMoved.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileMoved.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileMoved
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

        for setTarget in (self.bytesLogFileMoved.set_target_from_file, self.bytesLogFileMoved.set_target_from_instance):
            self.bytesLogFileMoved.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMoved.targetLogIsValid == True
            assert self.bytesLogFileMoved.targetLogEntryCount == 2
            assert self.bytesLogFileMoved.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileMoved.targetLogIsValid == False
            assert self.bytesLogFileMoved.targetLogEntryCount == 2
            assert self.bytesLogFileMoved.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileMoved.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileMoved()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileMoved(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileMoved, attrName, newValue)
            assert getattr(self.bytesLogFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileMoved, attrName, badValue)

            assert getattr(self.bytesLogFileMoved, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileMoved, attrName)
            assert getattr(self.bytesLogFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileMoved, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileMoved, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileMoved.check_attributes_conformity() == False
            assert self.bytesLogFileMoved.to_dict() == {}
            assert str(self.bytesLogFileMoved) == "class not conform"

            setattr(self.bytesLogFileMoved, f"_{attrName}", goodValue)
            assert self.bytesLogFileMoved.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileMoved.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileMoved.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileMoved
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileMoved.to_dict()
        checksum = self.bytesLogFileMoved.checksum

        assert self.bytesLogFileMoved.update("not_a_dict") == False
        assert self.bytesLogFileMoved.update({"unknownKey": 1}) == False
        assert self.bytesLogFileMoved.from_dict("not_a_dict") == False
        assert self.bytesLogFileMoved.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileMoved.checksum == checksum

        with mock.patch.object(BytesFileMoved, "to_dict", return_value=False):
            assert self.bytesLogFileMoved.to_dict() == {}
        with mock.patch.object(BytesFileMoved, "from_dict", return_value=False):
            assert self.bytesLogFileMoved.from_dict(data) == False
        with mock.patch.object(BytesFileMoved, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileMoved.check_attributes_conformity() == False

        self.bytesLogFileMoved.lock()
        assert self.bytesLogFileMoved.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileMoved.from_dict(data) == False