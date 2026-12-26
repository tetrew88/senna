"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileDeleted import *

class Test_bytesLogFileDeleted_u(unittest.TestCase):
    """
        testing class of the BytesLogFileDeleted

            attribute:
                bytesLogFileDeleted: class to test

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
        self.bytesLogFileDeleted = BytesLogFileDeleted(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="delete",
            destinationPath="",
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
            event="bytes log file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileDeleted, BytesLogFileDeleted)
        assert isinstance(self.bytesLogFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesLogFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDeleted, ClassEvent)
        assert isinstance(self.bytesLogFileDeleted, Event)
        assert isinstance(self.bytesLogFileDeleted, MainClass)
        assert isinstance(self.bytesLogFileDeleted, Exception)

        assert self.bytesLogFileDeleted.id == 1
        assert self.bytesLogFileDeleted.targetFilePath == "data/report.log"
        assert self.bytesLogFileDeleted.fileAction == "delete"
        assert self.bytesLogFileDeleted.destinationPath == ""
        assert self.bytesLogFileDeleted.targetFileSize == 100
        assert self.bytesLogFileDeleted.targetFileName == "report.log"
        assert self.bytesLogFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileDeleted.targetId == 42
        assert self.bytesLogFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileDeleted.eventType == "bytesLogFileManipulationEvent"
        assert self.bytesLogFileDeleted.event == "bytes log file deleted"
        assert self.bytesLogFileDeleted.classType == "BytesLogFileDeleted"
        assert self.bytesLogFileDeleted.className == "BytesLogFileDeleted"
        assert self.bytesLogFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileManipulationEvent"
        assert defaultEvt.event == "bytes log file deleted"
        assert defaultEvt.classType == "BytesLogFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileDeleted):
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
            BytesLogFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileDeleted.to_dict()
        createdEvent = BytesLogFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeleted.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileDeleted.to_json()
        createdEvent = BytesLogFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileDeleted.to_bytes()
        createdEvent = BytesLogFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileDeleted.set_target_from_file, self.bytesLogFileDeleted.set_target_from_instance):
            self.bytesLogFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeleted.targetId == 55
            assert self.bytesLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeleted.targetClassName == "CustomFile"
            assert self.bytesLogFileDeleted.targetClassId == 12
            assert self.bytesLogFileDeleted.targetClassCode == 0x120
            assert self.bytesLogFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeleted.targetFileName == sourceFile.fileName
            assert self.bytesLogFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileDeleted.lock()
        assert self.bytesLogFileDeleted.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileDeleted.update({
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
        assert self.bytesLogFileDeleted.targetFileSize == 88
        assert self.bytesLogFileDeleted.targetFilePath == "data/updated.log"
        assert self.bytesLogFileDeleted.targetFileName == "updated.log"
        assert self.bytesLogFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileDeleted.targetId == 43
        assert self.bytesLogFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDeleted(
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
            event="bytes log file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of bytes log file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file deleted event_identity",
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
                BytesLogFileDeleted.__init_from_dict__(instance.to_dict()),
                BytesLogFileDeleted.__init_from_json__(instance.to_json()),
                BytesLogFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileDeleted, FileEvent)
        assert isinstance(self.bytesLogFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesLogFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesLogFileDeleted, FileDeleted)
        assert isinstance(self.bytesLogFileDeleted, BytesFileEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesFileManipulationEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesFileDeleted)
        assert isinstance(self.bytesLogFileDeleted, LogFileEvent)
        assert isinstance(self.bytesLogFileDeleted, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileDeleted, LogFileManipulationEvent)
        assert isinstance(self.bytesLogFileDeleted, LogFileDeleted)
        assert isinstance(self.bytesLogFileDeleted, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileDeleted, BytesLogFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileDeleted.set_target_from_file, self.bytesLogFileDeleted.set_target_from_instance):
            self.bytesLogFileDeleted.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeleted.targetBytesIsAnalyzed == True
            assert self.bytesLogFileDeleted.targetBytesFormat == "png"
            assert self.bytesLogFileDeleted.targetBytesIsBinary == True

            checksum = self.bytesLogFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDeleted.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileDeleted()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileDeleted, attrName, newValue)
            assert getattr(self.bytesLogFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDeleted, attrName, badValue)

            assert getattr(self.bytesLogFileDeleted, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileDeleted, attrName)
            assert getattr(self.bytesLogFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDeleted.check_attributes_conformity() == False
            assert self.bytesLogFileDeleted.to_dict() == {}
            assert str(self.bytesLogFileDeleted) == "class not conform"

            setattr(self.bytesLogFileDeleted, f"_{attrName}", goodValue)
            assert self.bytesLogFileDeleted.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileDeleted.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileDeleted.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDeleted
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

        for setTarget in (self.bytesLogFileDeleted.set_target_from_file, self.bytesLogFileDeleted.set_target_from_instance):
            self.bytesLogFileDeleted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeleted.targetLogIsValid == True
            assert self.bytesLogFileDeleted.targetLogEntryCount == 2
            assert self.bytesLogFileDeleted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileDeleted.targetLogIsValid == False
            assert self.bytesLogFileDeleted.targetLogEntryCount == 2
            assert self.bytesLogFileDeleted.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDeleted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileDeleted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileDeleted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileDeleted, attrName, newValue)
            assert getattr(self.bytesLogFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDeleted, attrName, badValue)

            assert getattr(self.bytesLogFileDeleted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileDeleted, attrName)
            assert getattr(self.bytesLogFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDeleted.check_attributes_conformity() == False
            assert self.bytesLogFileDeleted.to_dict() == {}
            assert str(self.bytesLogFileDeleted) == "class not conform"

            setattr(self.bytesLogFileDeleted, f"_{attrName}", goodValue)
            assert self.bytesLogFileDeleted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileDeleted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileDeleted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDeleted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileDeleted.to_dict()
        checksum = self.bytesLogFileDeleted.checksum

        assert self.bytesLogFileDeleted.update("not_a_dict") == False
        assert self.bytesLogFileDeleted.update({"unknownKey": 1}) == False
        assert self.bytesLogFileDeleted.from_dict("not_a_dict") == False
        assert self.bytesLogFileDeleted.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDeleted.checksum == checksum

        with mock.patch.object(BytesFileDeleted, "to_dict", return_value=False):
            assert self.bytesLogFileDeleted.to_dict() == {}
        with mock.patch.object(BytesFileDeleted, "from_dict", return_value=False):
            assert self.bytesLogFileDeleted.from_dict(data) == False
        with mock.patch.object(BytesFileDeleted, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileDeleted.check_attributes_conformity() == False

        self.bytesLogFileDeleted.lock()
        assert self.bytesLogFileDeleted.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDeleted.from_dict(data) == False