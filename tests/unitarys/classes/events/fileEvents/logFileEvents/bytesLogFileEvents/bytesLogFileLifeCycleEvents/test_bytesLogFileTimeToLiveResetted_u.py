"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveResetted import *

class Test_bytesLogFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTimeToLiveResetted

            attribute:
                bytesLogFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesLogFileTimeToLiveResetted = BytesLogFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="bytes log file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesLogFileTimeToLiveResetted)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, Event)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, MainClass)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, Exception)

        assert self.bytesLogFileTimeToLiveResetted.id == 1
        assert self.bytesLogFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.bytesLogFileTimeToLiveResetted.newTimeToLive == 120
        assert self.bytesLogFileTimeToLiveResetted.targetFilePath == "data/report.log"
        assert self.bytesLogFileTimeToLiveResetted.targetFileName == "report.log"
        assert self.bytesLogFileTimeToLiveResetted.targetFileSize == 100
        assert self.bytesLogFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileTimeToLiveResetted.targetId == 42
        assert self.bytesLogFileTimeToLiveResetted.eventType == "bytesLogFileLifeCycleEvent"
        assert self.bytesLogFileTimeToLiveResetted.event == "bytes log file time to live resetted"
        assert self.bytesLogFileTimeToLiveResetted.classType == "BytesLogFileTimeToLiveResetted"
        assert self.bytesLogFileTimeToLiveResetted.className == "BytesLogFileTimeToLiveResetted"
        assert self.bytesLogFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultEvt.event == "bytes log file time to live resetted"
        assert defaultEvt.classType == "BytesLogFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTimeToLiveResetted.to_dict()
        createdEvent = BytesLogFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileTimeToLiveResetted.to_json()
        createdEvent = BytesLogFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileTimeToLiveResetted.to_bytes()
        createdEvent = BytesLogFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = BytesLogFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.bytesLogFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.bytesLogFileTimeToLiveResetted.targetId == 77
        assert self.bytesLogFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.bytesLogFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.bytesLogFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.bytesLogFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.bytesLogFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.bytesLogFileTimeToLiveResetted._readOnly = True
        assert self.bytesLogFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.bytesLogFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileTimeToLiveResetted.set_target_from_file, self.bytesLogFileTimeToLiveResetted.set_target_from_instance):
            self.bytesLogFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveResetted.targetId == 55
            assert self.bytesLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.bytesLogFileTimeToLiveResetted.targetClassId == 12
            assert self.bytesLogFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.bytesLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.bytesLogFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileTimeToLiveResetted.targetId == 55
            assert self.bytesLogFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.bytesLogFileTimeToLiveResetted.newTimeToLive == 3600

        self.bytesLogFileTimeToLiveResetted.lock()
        assert self.bytesLogFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileTimeToLiveResetted.update({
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
        assert self.bytesLogFileTimeToLiveResetted.targetFilePath == "data/updated.log"
        assert self.bytesLogFileTimeToLiveResetted.targetFileName == "updated.log"
        assert self.bytesLogFileTimeToLiveResetted.targetFileSize == 88
        assert self.bytesLogFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileTimeToLiveResetted.targetId == 43
        assert self.bytesLogFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="bytes log file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of bytes log file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file time to live resetted event_identity",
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
                BytesLogFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                BytesLogFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                BytesLogFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesFileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesFileTimeToLiveResetted)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, LogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, LogFileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, LogFileTimeToLiveResetted)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesLogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveResetted, BytesLogFileTimeToLiveUpdated)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTimeToLiveResetted.set_target_from_file, self.bytesLogFileTimeToLiveResetted.set_target_from_instance):
            self.bytesLogFileTimeToLiveResetted.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveResetted.targetBytesIsAnalyzed == True
            assert self.bytesLogFileTimeToLiveResetted.targetBytesFormat == "png"
            assert self.bytesLogFileTimeToLiveResetted.targetBytesIsBinary == True

            checksum = self.bytesLogFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTimeToLiveResetted.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileTimeToLiveResetted()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.bytesLogFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.bytesLogFileTimeToLiveResetted, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileTimeToLiveResetted, attrName)
            assert getattr(self.bytesLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.bytesLogFileTimeToLiveResetted.to_dict() == {}
            assert str(self.bytesLogFileTimeToLiveResetted) == "class not conform"

            setattr(self.bytesLogFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.bytesLogFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileTimeToLiveResetted.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileTimeToLiveResetted.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTimeToLiveResetted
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

        for setTarget in (self.bytesLogFileTimeToLiveResetted.set_target_from_file, self.bytesLogFileTimeToLiveResetted.set_target_from_instance):
            self.bytesLogFileTimeToLiveResetted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveResetted.targetLogIsValid == True
            assert self.bytesLogFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.bytesLogFileTimeToLiveResetted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileTimeToLiveResetted.targetLogIsValid == False
            assert self.bytesLogFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.bytesLogFileTimeToLiveResetted.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTimeToLiveResetted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileTimeToLiveResetted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveResetted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.bytesLogFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.bytesLogFileTimeToLiveResetted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileTimeToLiveResetted, attrName)
            assert getattr(self.bytesLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.bytesLogFileTimeToLiveResetted.to_dict() == {}
            assert str(self.bytesLogFileTimeToLiveResetted) == "class not conform"

            setattr(self.bytesLogFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.bytesLogFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileTimeToLiveResetted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileTimeToLiveResetted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTimeToLiveResetted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileTimeToLiveResetted.to_dict()
        checksum = self.bytesLogFileTimeToLiveResetted.checksum

        assert self.bytesLogFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.bytesLogFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.bytesLogFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.bytesLogFileTimeToLiveResetted.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(BytesFileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.bytesLogFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(BytesFileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.bytesLogFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(BytesFileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileTimeToLiveResetted.check_attributes_conformity() == False

        self.bytesLogFileTimeToLiveResetted.lock()
        assert self.bytesLogFileTimeToLiveResetted.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_bytes_file_with_timeToLive(self):
        assert self.bytesLogFileTimeToLiveResetted.set_target_from_file(BytesLogFile(id=2, timeToLive=120)) == True
        assert self.bytesLogFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.bytesLogFileTimeToLiveResetted.newTimeToLive == 120