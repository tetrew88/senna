"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileManipulationEvent import *

class Test_bytesLogFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileManipulationEvent

            attribute:
                bytesLogFileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesLogFileManipulationEvent = BytesLogFileManipulationEvent(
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
            event="bytes log file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileManipulationEvent, BytesLogFileManipulationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, ClassEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, Event)
        assert isinstance(self.bytesLogFileManipulationEvent, MainClass)
        assert isinstance(self.bytesLogFileManipulationEvent, Exception)

        assert self.bytesLogFileManipulationEvent.id == 1
        assert self.bytesLogFileManipulationEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileManipulationEvent.fileAction == "move"
        assert self.bytesLogFileManipulationEvent.destinationPath == "data/archive/report.log"
        assert self.bytesLogFileManipulationEvent.targetFileSize == 100
        assert self.bytesLogFileManipulationEvent.targetFileName == "report.log"
        assert self.bytesLogFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileManipulationEvent.targetId == 42
        assert self.bytesLogFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileManipulationEvent.eventType == "bytesLogFileManipulationEvent"
        assert self.bytesLogFileManipulationEvent.event == "bytes log file manipulation event"
        assert self.bytesLogFileManipulationEvent.classType == "BytesLogFileManipulationEvent"
        assert self.bytesLogFileManipulationEvent.className == "BytesLogFileManipulationEvent"
        assert self.bytesLogFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileManipulationEvent"
        assert defaultEvt.event == "bytes log file manipulation event"
        assert defaultEvt.classType == "BytesLogFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileManipulationEvent):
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
            BytesLogFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileManipulationEvent.to_dict()
        createdEvent = BytesLogFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileManipulationEvent)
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
            BytesLogFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileManipulationEvent.to_json()
        createdEvent = BytesLogFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileManipulationEvent.to_bytes()
        createdEvent = BytesLogFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.bytesLogFileManipulationEvent.destinationPath == "data/archive/report.log"

    def test_destinationPath_setter(self):
        self.bytesLogFileManipulationEvent.destinationPath = "updated"
        assert self.bytesLogFileManipulationEvent.destinationPath == "updated"

        self.bytesLogFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileManipulationEvent.destinationPath = "blocked"
        self.bytesLogFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.bytesLogFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.bytesLogFileManipulationEvent, "_destinationPath", new=123):
            assert self.bytesLogFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileManipulationEvent.to_dict() == {}
            assert str(self.bytesLogFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileManipulationEvent.update(updateData) == True
        assert self.bytesLogFileManipulationEvent.id == 99
        assert self.bytesLogFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.bytesLogFileManipulationEvent.targetId == 88

        assert self.bytesLogFileManipulationEvent.update(False) == False
        assert self.bytesLogFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileManipulationEvent._readOnly = True
        assert self.bytesLogFileManipulationEvent.update(updateData) == False
        self.bytesLogFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.log"
        assert "checksum" in data
        assert "checksum" not in self.bytesLogFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesLogFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.bytesLogFileManipulationEvent.from_dict(data) == True
        assert self.bytesLogFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.bytesLogFileManipulationEvent.from_dict(False) == False
        assert self.bytesLogFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileManipulationEvent._readOnly = True
        assert self.bytesLogFileManipulationEvent.from_dict(data) == False
        self.bytesLogFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.log" in strOutput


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

        for setTarget in (self.bytesLogFileManipulationEvent.set_target_from_file, self.bytesLogFileManipulationEvent.set_target_from_instance):
            self.bytesLogFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileManipulationEvent.targetId == 55
            assert self.bytesLogFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileManipulationEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileManipulationEvent.targetClassId == 12
            assert self.bytesLogFileManipulationEvent.targetClassCode == 0x120
            assert self.bytesLogFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileManipulationEvent.lock()
        assert self.bytesLogFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileManipulationEvent.update({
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
        assert self.bytesLogFileManipulationEvent.targetFileSize == 88
        assert self.bytesLogFileManipulationEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileManipulationEvent.targetFileName == "updated.log"
        assert self.bytesLogFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileManipulationEvent.targetId == 43
        assert self.bytesLogFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileManipulationEvent(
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
            event="bytes log file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of bytes log file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file manipulation event_identity",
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
                BytesLogFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileManipulationEvent.__init_from_json__(instance.to_json()),
                BytesLogFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileManipulationEvent, FileEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesFileManipulationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, LogFileManipulationEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileManipulationEvent, BytesLogFileOperationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileManipulationEvent.set_target_from_file, self.bytesLogFileManipulationEvent.set_target_from_instance):
            self.bytesLogFileManipulationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileManipulationEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileManipulationEvent.targetBytesFormat == "png"
            assert self.bytesLogFileManipulationEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileManipulationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileManipulationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileManipulationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileManipulationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileManipulationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileManipulationEvent, attrName)
            assert getattr(self.bytesLogFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileManipulationEvent.to_dict() == {}
            assert str(self.bytesLogFileManipulationEvent) == "class not conform"

            setattr(self.bytesLogFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileManipulationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileManipulationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileManipulationEvent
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

        for setTarget in (self.bytesLogFileManipulationEvent.set_target_from_file, self.bytesLogFileManipulationEvent.set_target_from_instance):
            self.bytesLogFileManipulationEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileManipulationEvent.targetLogIsValid == True
            assert self.bytesLogFileManipulationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileManipulationEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileManipulationEvent.targetLogIsValid == False
            assert self.bytesLogFileManipulationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileManipulationEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileManipulationEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileManipulationEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileManipulationEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileManipulationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileManipulationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileManipulationEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileManipulationEvent, attrName)
            assert getattr(self.bytesLogFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileManipulationEvent.to_dict() == {}
            assert str(self.bytesLogFileManipulationEvent) == "class not conform"

            setattr(self.bytesLogFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileManipulationEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileManipulationEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileManipulationEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileManipulationEvent.to_dict()
        checksum = self.bytesLogFileManipulationEvent.checksum

        assert self.bytesLogFileManipulationEvent.update("not_a_dict") == False
        assert self.bytesLogFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileManipulationEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileManipulationEvent.checksum == checksum

        with mock.patch.object(BytesFileManipulationEvent, "to_dict", return_value=False):
            assert self.bytesLogFileManipulationEvent.to_dict() == {}
        with mock.patch.object(BytesFileManipulationEvent, "from_dict", return_value=False):
            assert self.bytesLogFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileManipulationEvent.check_attributes_conformity() == False

        self.bytesLogFileManipulationEvent.lock()
        assert self.bytesLogFileManipulationEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileManipulationEvent.from_dict(data) == False