"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRotated import *

class Test_bytesLogFileRotated_u(unittest.TestCase):
    """
        testing class of the BytesLogFileRotated

            attribute:
                bytesLogFileRotated: class to test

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
        self.bytesLogFileRotated = BytesLogFileRotated(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="rotate",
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
            event="bytes log file rotated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileRotated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileRotated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["logFileRotatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileRotated, BytesLogFileRotated)
        assert isinstance(self.bytesLogFileRotated, FileManipulationEvent)
        assert isinstance(self.bytesLogFileRotated, FileOperationEvent)
        assert isinstance(self.bytesLogFileRotated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileRotated, ClassEvent)
        assert isinstance(self.bytesLogFileRotated, Event)
        assert isinstance(self.bytesLogFileRotated, MainClass)
        assert isinstance(self.bytesLogFileRotated, Exception)

        assert self.bytesLogFileRotated.id == 1
        assert self.bytesLogFileRotated.targetFilePath == "data/report.log"
        assert self.bytesLogFileRotated.fileAction == "rotate"
        assert self.bytesLogFileRotated.destinationPath == "data/archive/report.log"
        assert self.bytesLogFileRotated.targetFileSize == 100
        assert self.bytesLogFileRotated.targetFileName == "report.log"
        assert self.bytesLogFileRotated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileRotated.targetId == 42
        assert self.bytesLogFileRotated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileRotated.eventType == "bytesLogFileManipulationEvent"
        assert self.bytesLogFileRotated.event == "bytes log file rotated"
        assert self.bytesLogFileRotated.classType == "BytesLogFileRotated"
        assert self.bytesLogFileRotated.className == "BytesLogFileRotated"
        assert self.bytesLogFileRotated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileRotated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rotate"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileManipulationEvent"
        assert defaultEvt.event == "bytes log file rotated"
        assert defaultEvt.classType == "BytesLogFileRotated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileRotated):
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
            BytesLogFileRotated(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileRotated(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileRotated(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileRotated.to_dict()
        createdEvent = BytesLogFileRotated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRotated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRotated.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileRotated.to_json()
        createdEvent = BytesLogFileRotated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRotated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRotated.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileRotated.to_bytes()
        createdEvent = BytesLogFileRotated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRotated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRotated.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileRotated.set_target_from_file, self.bytesLogFileRotated.set_target_from_instance):
            self.bytesLogFileRotated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRotated.targetId == 55
            assert self.bytesLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRotated.targetClassName == "CustomFile"
            assert self.bytesLogFileRotated.targetClassId == 12
            assert self.bytesLogFileRotated.targetClassCode == 0x120
            assert self.bytesLogFileRotated.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRotated.targetFileName == sourceFile.fileName
            assert self.bytesLogFileRotated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileRotated.lock()
        assert self.bytesLogFileRotated.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileRotated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileRotated.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileRotated.update({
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
        assert self.bytesLogFileRotated.targetFileSize == 88
        assert self.bytesLogFileRotated.targetFilePath == "data/updated.log"
        assert self.bytesLogFileRotated.targetFileName == "updated.log"
        assert self.bytesLogFileRotated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileRotated.targetId == 43
        assert self.bytesLogFileRotated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileRotated(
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
            event="bytes log file rotated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="LogFileRotated_identity",
            description="instance of bytes log file rotated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="LogFileRotated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file rotated event_identity",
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
                BytesLogFileRotated.__init_from_dict__(instance.to_dict()),
                BytesLogFileRotated.__init_from_json__(instance.to_json()),
                BytesLogFileRotated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileRotated, FileEvent)
        assert isinstance(self.bytesLogFileRotated, FileOperationEvent)
        assert isinstance(self.bytesLogFileRotated, FileManipulationEvent)
        assert isinstance(self.bytesLogFileRotated, BytesFileEvent)
        assert isinstance(self.bytesLogFileRotated, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileRotated, BytesFileManipulationEvent)
        assert isinstance(self.bytesLogFileRotated, LogFileEvent)
        assert isinstance(self.bytesLogFileRotated, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileRotated, LogFileManipulationEvent)
        assert isinstance(self.bytesLogFileRotated, LogFileRotated)
        assert isinstance(self.bytesLogFileRotated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileRotated, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileRotated, BytesLogFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileRotated.set_target_from_file, self.bytesLogFileRotated.set_target_from_instance):
            self.bytesLogFileRotated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRotated.targetBytesIsAnalyzed == True
            assert self.bytesLogFileRotated.targetBytesFormat == "png"
            assert self.bytesLogFileRotated.targetBytesIsBinary == True

            checksum = self.bytesLogFileRotated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileRotated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileRotated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileRotated, attrName, newValue)
            assert getattr(self.bytesLogFileRotated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileRotated, attrName, badValue)

            assert getattr(self.bytesLogFileRotated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileRotated, attrName)
            assert getattr(self.bytesLogFileRotated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileRotated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileRotated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileRotated.check_attributes_conformity() == False
            assert self.bytesLogFileRotated.to_dict() == {}
            assert str(self.bytesLogFileRotated) == "class not conform"

            setattr(self.bytesLogFileRotated, f"_{attrName}", goodValue)
            assert self.bytesLogFileRotated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileRotated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileRotated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileRotated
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

        for setTarget in (self.bytesLogFileRotated.set_target_from_file, self.bytesLogFileRotated.set_target_from_instance):
            self.bytesLogFileRotated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRotated.targetLogIsValid == True
            assert self.bytesLogFileRotated.targetLogEntryCount == 2
            assert self.bytesLogFileRotated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileRotated.targetLogIsValid == False
            assert self.bytesLogFileRotated.targetLogEntryCount == 2
            assert self.bytesLogFileRotated.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileRotated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileRotated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileRotated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileRotated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileRotated, attrName, newValue)
            assert getattr(self.bytesLogFileRotated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileRotated, attrName, badValue)

            assert getattr(self.bytesLogFileRotated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileRotated, attrName)
            assert getattr(self.bytesLogFileRotated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileRotated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileRotated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileRotated.check_attributes_conformity() == False
            assert self.bytesLogFileRotated.to_dict() == {}
            assert str(self.bytesLogFileRotated) == "class not conform"

            setattr(self.bytesLogFileRotated, f"_{attrName}", goodValue)
            assert self.bytesLogFileRotated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileRotated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileRotated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileRotated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileRotated.to_dict()
        checksum = self.bytesLogFileRotated.checksum

        assert self.bytesLogFileRotated.update("not_a_dict") == False
        assert self.bytesLogFileRotated.update({"unknownKey": 1}) == False
        assert self.bytesLogFileRotated.from_dict("not_a_dict") == False
        assert self.bytesLogFileRotated.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileRotated.checksum == checksum

        with mock.patch.object(LogFileRotated, "to_dict", return_value=False):
            assert self.bytesLogFileRotated.to_dict() == {}
        with mock.patch.object(LogFileRotated, "from_dict", return_value=False):
            assert self.bytesLogFileRotated.from_dict(data) == False
        with mock.patch.object(LogFileRotated, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileRotated.check_attributes_conformity() == False

        self.bytesLogFileRotated.lock()
        assert self.bytesLogFileRotated.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileRotated.from_dict(data) == False