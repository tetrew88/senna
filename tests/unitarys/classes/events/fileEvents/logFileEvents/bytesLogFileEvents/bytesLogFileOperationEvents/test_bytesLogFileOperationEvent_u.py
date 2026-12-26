"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileOperationEvent import *

class Test_bytesLogFileOperationEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileOperationEvent

            attribute:
                bytesLogFileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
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
        self.bytesLogFileOperationEvent = BytesLogFileOperationEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileOperationEvent",
            event="bytes log file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileOperationEvent, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileOperationEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileOperationEvent, ClassEvent)
        assert isinstance(self.bytesLogFileOperationEvent, Event)
        assert isinstance(self.bytesLogFileOperationEvent, MainClass)
        assert isinstance(self.bytesLogFileOperationEvent, Exception)

        assert self.bytesLogFileOperationEvent.id == 1
        assert self.bytesLogFileOperationEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileOperationEvent.fileAction == "read"
        assert self.bytesLogFileOperationEvent.targetFileSize == 100
        assert self.bytesLogFileOperationEvent.targetFileName == "report.log"
        assert self.bytesLogFileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileOperationEvent.targetId == 42
        assert self.bytesLogFileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileOperationEvent.eventType == "bytesLogFileOperationEvent"
        assert self.bytesLogFileOperationEvent.event == "bytes log file operation event"
        assert self.bytesLogFileOperationEvent.classType == "BytesLogFileOperationEvent"
        assert self.bytesLogFileOperationEvent.className == "BytesLogFileOperationEvent"
        assert self.bytesLogFileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileOperationEvent"
        assert defaultEvt.event == "bytes log file operation event"
        assert defaultEvt.classType == "BytesLogFileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileOperationEvent.to_dict()
        createdEvent = BytesLogFileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileOperationEvent.to_json()
        createdEvent = BytesLogFileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileOperationEvent.to_bytes()
        createdEvent = BytesLogFileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.bytesLogFileOperationEvent.targetFilePath == "data/report.log"

    def test_targetFilePath_setter(self):
        self.bytesLogFileOperationEvent.targetFilePath = "updated"
        assert self.bytesLogFileOperationEvent.targetFilePath == "updated"

        self.bytesLogFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileOperationEvent.targetFilePath = "blocked"
        self.bytesLogFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.bytesLogFileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.bytesLogFileOperationEvent.fileAction = "updated"
        assert self.bytesLogFileOperationEvent.fileAction == "updated"

        self.bytesLogFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileOperationEvent.fileAction = "blocked"
        self.bytesLogFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.bytesLogFileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.bytesLogFileOperationEvent, "_targetFilePath", new=123):
            assert self.bytesLogFileOperationEvent.check_targetFilePath_conformity() == False
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileOperationEvent.to_dict() == {}
            assert str(self.bytesLogFileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.bytesLogFileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.bytesLogFileOperationEvent, "_fileAction", new=123):
            assert self.bytesLogFileOperationEvent.check_fileAction_conformity() == False
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileOperationEvent.to_dict() == {}
            assert str(self.bytesLogFileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileOperationEvent.update(updateData) == True
        assert self.bytesLogFileOperationEvent.id == 99
        assert self.bytesLogFileOperationEvent.targetFilePath == "updated_path"
        assert self.bytesLogFileOperationEvent.fileAction == "updated_fileAction"
        assert self.bytesLogFileOperationEvent.targetId == 88

        assert self.bytesLogFileOperationEvent.update(False) == False
        assert self.bytesLogFileOperationEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileOperationEvent._readOnly = True
        assert self.bytesLogFileOperationEvent.update(updateData) == False
        self.bytesLogFileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.bytesLogFileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesLogFileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.bytesLogFileOperationEvent.from_dict(data) == True
        assert self.bytesLogFileOperationEvent.targetFilePath == "loaded_path"
        assert self.bytesLogFileOperationEvent.fileAction == "loaded_fileAction"

        assert self.bytesLogFileOperationEvent.from_dict(False) == False
        assert self.bytesLogFileOperationEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileOperationEvent._readOnly = True
        assert self.bytesLogFileOperationEvent.from_dict(data) == False
        self.bytesLogFileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.log" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.bytesLogFileOperationEvent.set_target_from_file, self.bytesLogFileOperationEvent.set_target_from_instance):
            self.bytesLogFileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationEvent.targetId == 55
            assert self.bytesLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileOperationEvent.targetClassId == 12
            assert self.bytesLogFileOperationEvent.targetClassCode == 0x120
            assert self.bytesLogFileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileOperationEvent.lock()
        assert self.bytesLogFileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileOperationEvent.update({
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
        assert self.bytesLogFileOperationEvent.targetFileSize == 88
        assert self.bytesLogFileOperationEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileOperationEvent.targetFileName == "updated.log"
        assert self.bytesLogFileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileOperationEvent.targetId == 43
        assert self.bytesLogFileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="bytes log file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of bytes log file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file operation event_identity",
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
                BytesLogFileOperationEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileOperationEvent.__init_from_json__(instance.to_json()),
                BytesLogFileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileOperationEvent, FileEvent)
        assert isinstance(self.bytesLogFileOperationEvent, FileOperationEvent)
        assert isinstance(self.bytesLogFileOperationEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileOperationEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileOperationEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileOperationEvent, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileOperationEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileOperationEvent.set_target_from_file, self.bytesLogFileOperationEvent.set_target_from_instance):
            self.bytesLogFileOperationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileOperationEvent.targetBytesFormat == "png"
            assert self.bytesLogFileOperationEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileOperationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileOperationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileOperationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileOperationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileOperationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileOperationEvent, attrName)
            assert getattr(self.bytesLogFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileOperationEvent.to_dict() == {}
            assert str(self.bytesLogFileOperationEvent) == "class not conform"

            setattr(self.bytesLogFileOperationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileOperationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileOperationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileOperationEvent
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

        for setTarget in (self.bytesLogFileOperationEvent.set_target_from_file, self.bytesLogFileOperationEvent.set_target_from_instance):
            self.bytesLogFileOperationEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileOperationEvent.targetLogIsValid == True
            assert self.bytesLogFileOperationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileOperationEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileOperationEvent.targetLogIsValid == False
            assert self.bytesLogFileOperationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileOperationEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileOperationEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileOperationEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileOperationEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileOperationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileOperationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileOperationEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileOperationEvent, attrName)
            assert getattr(self.bytesLogFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileOperationEvent.to_dict() == {}
            assert str(self.bytesLogFileOperationEvent) == "class not conform"

            setattr(self.bytesLogFileOperationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileOperationEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileOperationEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileOperationEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileOperationEvent.to_dict()
        checksum = self.bytesLogFileOperationEvent.checksum

        assert self.bytesLogFileOperationEvent.update("not_a_dict") == False
        assert self.bytesLogFileOperationEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileOperationEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileOperationEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileOperationEvent.checksum == checksum

        with mock.patch.object(BytesFileOperationEvent, "to_dict", return_value=False):
            assert self.bytesLogFileOperationEvent.to_dict() == {}
        with mock.patch.object(BytesFileOperationEvent, "from_dict", return_value=False):
            assert self.bytesLogFileOperationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileOperationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileOperationEvent.check_attributes_conformity() == False

        self.bytesLogFileOperationEvent.lock()
        assert self.bytesLogFileOperationEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileOperationEvent.from_dict(data) == False