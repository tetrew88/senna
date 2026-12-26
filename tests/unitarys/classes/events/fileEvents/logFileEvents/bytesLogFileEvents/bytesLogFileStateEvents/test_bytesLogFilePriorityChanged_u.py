"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFilePriorityChanged import *

class Test_bytesLogFilePriorityChanged_u(unittest.TestCase):
    """
        testing class of the BytesLogFilePriorityChanged

            attribute:
                bytesLogFilePriorityChanged: class to test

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
        self.bytesLogFilePriorityChanged = BytesLogFilePriorityChanged(
            id=1,
            stateName="priority",
            oldState="0",
            newState="3",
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
            eventType="bytesLogFileStateEvent",
            event="bytes log file priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFilePriorityChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFilePriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFilePriorityChanged, BytesLogFilePriorityChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, FileStateChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, FileStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, ClassStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesLogFileEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, ClassEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, Event)
        assert isinstance(self.bytesLogFilePriorityChanged, MainClass)
        assert isinstance(self.bytesLogFilePriorityChanged, Exception)

        assert self.bytesLogFilePriorityChanged.id == 1
        assert self.bytesLogFilePriorityChanged.stateName == "priority"
        assert self.bytesLogFilePriorityChanged.oldState == "0"
        assert self.bytesLogFilePriorityChanged.newState == "3"
        assert self.bytesLogFilePriorityChanged.targetFilePath == "data/report.log"
        assert self.bytesLogFilePriorityChanged.targetFileName == "report.log"
        assert self.bytesLogFilePriorityChanged.targetFileSize == 100
        assert self.bytesLogFilePriorityChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFilePriorityChanged.targetId == 42
        assert self.bytesLogFilePriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFilePriorityChanged.eventType == "bytesLogFileStateEvent"
        assert self.bytesLogFilePriorityChanged.event == "bytes log file priority changed"
        assert self.bytesLogFilePriorityChanged.classType == "BytesLogFilePriorityChanged"
        assert self.bytesLogFilePriorityChanged.className == "BytesLogFilePriorityChanged"
        assert self.bytesLogFilePriorityChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFilePriorityChanged(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "priority"
        assert defaultEvt.oldState == "0"
        assert defaultEvt.newState == "1"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileStateEvent"
        assert defaultEvt.event == "bytes log file priority changed"
        assert defaultEvt.classType == "BytesLogFilePriorityChanged"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFilePriorityChanged):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFilePriorityChanged.to_dict()
        createdEvent = BytesLogFilePriorityChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "priority"
        assert createdEvent.oldState == "0"
        assert createdEvent.newState == "3"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityChanged.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFilePriorityChanged.to_json()
        createdEvent = BytesLogFilePriorityChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityChanged.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFilePriorityChanged.to_bytes()
        createdEvent = BytesLogFilePriorityChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityChanged.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFilePriorityChanged.set_target_from_file, self.bytesLogFilePriorityChanged.set_target_from_instance):
            self.bytesLogFilePriorityChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityChanged.targetId == 55
            assert self.bytesLogFilePriorityChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityChanged.targetClassName == "CustomFile"
            assert self.bytesLogFilePriorityChanged.targetClassId == 12
            assert self.bytesLogFilePriorityChanged.targetClassCode == 0x120
            assert self.bytesLogFilePriorityChanged.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityChanged.targetFileName == sourceFile.fileName
            assert self.bytesLogFilePriorityChanged.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFilePriorityChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFilePriorityChanged.targetId == 55
            assert self.bytesLogFilePriorityChanged.targetFileSize == sourceFile.fileSize

        self.bytesLogFilePriorityChanged.lock()
        assert self.bytesLogFilePriorityChanged.set_target_from_file(sourceFile) == False
        assert self.bytesLogFilePriorityChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFilePriorityChanged.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFilePriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFilePriorityChanged.update({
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
        assert self.bytesLogFilePriorityChanged.targetFilePath == "data/updated.log"
        assert self.bytesLogFilePriorityChanged.targetFileName == "updated.log"
        assert self.bytesLogFilePriorityChanged.targetFileSize == 88
        assert self.bytesLogFilePriorityChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFilePriorityChanged.targetId == 43
        assert self.bytesLogFilePriorityChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFilePriorityChanged(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            eventType="fileStateEvent_identity",
            event="bytes log file priority changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePriorityChanged_identity",
            description="instance of bytes log file priority changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file priority changed event_identity",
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
                BytesLogFilePriorityChanged.__init_from_dict__(instance.to_dict()),
                BytesLogFilePriorityChanged.__init_from_json__(instance.to_json()),
                BytesLogFilePriorityChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFilePriorityChanged, FileEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, FileStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, FileStateChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, FilePriorityChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesFileEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesFileStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesFileStateChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesFilePriorityChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, LogFileEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, LogFileStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, LogFileStateChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, LogFilePriorityChanged)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesLogFileEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesLogFileStateEvent)
        assert isinstance(self.bytesLogFilePriorityChanged, BytesLogFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFilePriorityChanged.set_target_from_file, self.bytesLogFilePriorityChanged.set_target_from_instance):
            self.bytesLogFilePriorityChanged.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityChanged.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityChanged.targetBytesIsAnalyzed == True
            assert self.bytesLogFilePriorityChanged.targetBytesFormat == "png"
            assert self.bytesLogFilePriorityChanged.targetBytesIsBinary == True

            checksum = self.bytesLogFilePriorityChanged.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFilePriorityChanged.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFilePriorityChanged()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFilePriorityChanged, attrName, newValue)
            assert getattr(self.bytesLogFilePriorityChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFilePriorityChanged, attrName, badValue)

            assert getattr(self.bytesLogFilePriorityChanged, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFilePriorityChanged, attrName)
            assert getattr(self.bytesLogFilePriorityChanged, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFilePriorityChanged, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFilePriorityChanged, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFilePriorityChanged.check_attributes_conformity() == False
            assert self.bytesLogFilePriorityChanged.to_dict() == {}
            assert str(self.bytesLogFilePriorityChanged) == "class not conform"

            setattr(self.bytesLogFilePriorityChanged, f"_{attrName}", goodValue)
            assert self.bytesLogFilePriorityChanged.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFilePriorityChanged.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFilePriorityChanged.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFilePriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFilePriorityChanged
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

        for setTarget in (self.bytesLogFilePriorityChanged.set_target_from_file, self.bytesLogFilePriorityChanged.set_target_from_instance):
            self.bytesLogFilePriorityChanged.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityChanged.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityChanged.targetLogIsValid == True
            assert self.bytesLogFilePriorityChanged.targetLogEntryCount == 2
            assert self.bytesLogFilePriorityChanged.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFilePriorityChanged.targetLogIsValid == False
            assert self.bytesLogFilePriorityChanged.targetLogEntryCount == 2
            assert self.bytesLogFilePriorityChanged.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFilePriorityChanged.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFilePriorityChanged.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFilePriorityChanged()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityChanged(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFilePriorityChanged, attrName, newValue)
            assert getattr(self.bytesLogFilePriorityChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFilePriorityChanged, attrName, badValue)

            assert getattr(self.bytesLogFilePriorityChanged, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFilePriorityChanged, attrName)
            assert getattr(self.bytesLogFilePriorityChanged, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFilePriorityChanged, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFilePriorityChanged, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFilePriorityChanged.check_attributes_conformity() == False
            assert self.bytesLogFilePriorityChanged.to_dict() == {}
            assert str(self.bytesLogFilePriorityChanged) == "class not conform"

            setattr(self.bytesLogFilePriorityChanged, f"_{attrName}", goodValue)
            assert self.bytesLogFilePriorityChanged.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFilePriorityChanged.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFilePriorityChanged.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFilePriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFilePriorityChanged
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFilePriorityChanged.to_dict()
        checksum = self.bytesLogFilePriorityChanged.checksum

        assert self.bytesLogFilePriorityChanged.update("not_a_dict") == False
        assert self.bytesLogFilePriorityChanged.update({"unknownKey": 1}) == False
        assert self.bytesLogFilePriorityChanged.from_dict("not_a_dict") == False
        assert self.bytesLogFilePriorityChanged.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFilePriorityChanged.checksum == checksum

        with mock.patch.object(BytesFilePriorityChanged, "to_dict", return_value=False):
            assert self.bytesLogFilePriorityChanged.to_dict() == {}
        with mock.patch.object(BytesFilePriorityChanged, "from_dict", return_value=False):
            assert self.bytesLogFilePriorityChanged.from_dict(data) == False
        with mock.patch.object(BytesFilePriorityChanged, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFilePriorityChanged.check_attributes_conformity() == False

        self.bytesLogFilePriorityChanged.lock()
        assert self.bytesLogFilePriorityChanged.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFilePriorityChanged.from_dict(data) == False