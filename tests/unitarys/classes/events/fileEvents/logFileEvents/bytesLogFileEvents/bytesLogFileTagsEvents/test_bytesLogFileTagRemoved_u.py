"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagRemoved import *

class Test_bytesLogFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTagRemoved

            attribute:
                bytesLogFileTagRemoved: class to test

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
        self.bytesLogFileTagRemoved = BytesLogFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="bytesLogFileTagRemoved",
            event="bytes log file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileTagRemoved, BytesLogFileTagRemoved)
        assert isinstance(self.bytesLogFileTagRemoved, FileTagsEvent)
        assert isinstance(self.bytesLogFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.bytesLogFileTagRemoved, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTagRemoved, ClassEvent)
        assert isinstance(self.bytesLogFileTagRemoved, Event)
        assert isinstance(self.bytesLogFileTagRemoved, MainClass)
        assert isinstance(self.bytesLogFileTagRemoved, Exception)

        assert self.bytesLogFileTagRemoved.id == 1
        assert self.bytesLogFileTagRemoved.targetTag == "deprecated_tag"
        assert self.bytesLogFileTagRemoved.tagAction == "removed"
        assert self.bytesLogFileTagRemoved.targetFilePath == "data/report.log"
        assert self.bytesLogFileTagRemoved.targetFileName == "report.log"
        assert self.bytesLogFileTagRemoved.targetFileSize == 100
        assert self.bytesLogFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileTagRemoved.targetId == 42
        assert self.bytesLogFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.bytesLogFileTagRemoved.targetClassId == 10
        assert self.bytesLogFileTagRemoved.targetClassCode == 0x100
        assert self.bytesLogFileTagRemoved.eventType == "bytesLogFileTagRemoved"
        assert self.bytesLogFileTagRemoved.event == "bytes log file tag removed"
        assert self.bytesLogFileTagRemoved.classType == "BytesLogFileTagRemoved"
        assert self.bytesLogFileTagRemoved.className == "BytesLogFileTagRemoved"
        assert self.bytesLogFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = BytesLogFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "bytesLogFileTagsEvent"
        assert defaultFileTagRemoved.event == "bytes log file tag removed"
        assert defaultFileTagRemoved.classType == "BytesLogFileTagRemoved"
        assert defaultFileTagRemoved.className == "BytesLogFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(BytesLogFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTagRemoved.to_dict()
        createdEvent = BytesLogFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileTagRemoved.to_json()
        createdEvent = BytesLogFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesLogFileTagRemoved.id
        assert createdEvent.targetTag == self.bytesLogFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.bytesLogFileTagRemoved.tagAction
        assert createdEvent.targetId == self.bytesLogFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileTagRemoved.to_bytes()
        createdEvent = BytesLogFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesLogFileTagRemoved.id
        assert createdEvent.targetTag == self.bytesLogFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.bytesLogFileTagRemoved.tagAction
        assert createdEvent.targetId == self.bytesLogFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileTagRemoved.set_target_from_file, self.bytesLogFileTagRemoved.set_target_from_instance):
            self.bytesLogFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagRemoved.targetId == 55
            assert self.bytesLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagRemoved.targetClassName == "CustomFile"
            assert self.bytesLogFileTagRemoved.targetClassId == 12
            assert self.bytesLogFileTagRemoved.targetClassCode == 0x120
            assert self.bytesLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.bytesLogFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileTagRemoved.targetId == 55
            assert self.bytesLogFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.bytesLogFileTagRemoved.lock()
        assert self.bytesLogFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileTagRemoved.update({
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
        assert self.bytesLogFileTagRemoved.targetFilePath == "data/updated.log"
        assert self.bytesLogFileTagRemoved.targetFileName == "updated.log"
        assert self.bytesLogFileTagRemoved.targetFileSize == 88
        assert self.bytesLogFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileTagRemoved.targetId == 43
        assert self.bytesLogFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes log file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of bytes log file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file tag removed event_identity",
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
                BytesLogFileTagRemoved.__init_from_dict__(instance.to_dict()),
                BytesLogFileTagRemoved.__init_from_json__(instance.to_json()),
                BytesLogFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileTagRemoved, FileEvent)
        assert isinstance(self.bytesLogFileTagRemoved, FileTagsEvent)
        assert isinstance(self.bytesLogFileTagRemoved, FileTagRemoved)
        assert isinstance(self.bytesLogFileTagRemoved, BytesFileEvent)
        assert isinstance(self.bytesLogFileTagRemoved, BytesFileTagsEvent)
        assert isinstance(self.bytesLogFileTagRemoved, BytesFileTagRemoved)
        assert isinstance(self.bytesLogFileTagRemoved, LogFileEvent)
        assert isinstance(self.bytesLogFileTagRemoved, LogFileTagsEvent)
        assert isinstance(self.bytesLogFileTagRemoved, LogFileTagRemoved)
        assert isinstance(self.bytesLogFileTagRemoved, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTagRemoved, BytesLogFileTagsEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTagRemoved.set_target_from_file, self.bytesLogFileTagRemoved.set_target_from_instance):
            self.bytesLogFileTagRemoved.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagRemoved.targetBytesIsAnalyzed == True
            assert self.bytesLogFileTagRemoved.targetBytesFormat == "png"
            assert self.bytesLogFileTagRemoved.targetBytesIsBinary == True

            checksum = self.bytesLogFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagRemoved.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileTagRemoved()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileTagRemoved, attrName, newValue)
            assert getattr(self.bytesLogFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagRemoved, attrName, badValue)

            assert getattr(self.bytesLogFileTagRemoved, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileTagRemoved, attrName)
            assert getattr(self.bytesLogFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagRemoved.check_attributes_conformity() == False
            assert self.bytesLogFileTagRemoved.to_dict() == {}
            assert str(self.bytesLogFileTagRemoved) == "class not conform"

            setattr(self.bytesLogFileTagRemoved, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagRemoved.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileTagRemoved.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileTagRemoved.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagRemoved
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

        for setTarget in (self.bytesLogFileTagRemoved.set_target_from_file, self.bytesLogFileTagRemoved.set_target_from_instance):
            self.bytesLogFileTagRemoved.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagRemoved.targetLogIsValid == True
            assert self.bytesLogFileTagRemoved.targetLogEntryCount == 2
            assert self.bytesLogFileTagRemoved.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileTagRemoved.targetLogIsValid == False
            assert self.bytesLogFileTagRemoved.targetLogEntryCount == 2
            assert self.bytesLogFileTagRemoved.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagRemoved.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileTagRemoved()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTagRemoved(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileTagRemoved, attrName, newValue)
            assert getattr(self.bytesLogFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagRemoved, attrName, badValue)

            assert getattr(self.bytesLogFileTagRemoved, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileTagRemoved, attrName)
            assert getattr(self.bytesLogFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagRemoved.check_attributes_conformity() == False
            assert self.bytesLogFileTagRemoved.to_dict() == {}
            assert str(self.bytesLogFileTagRemoved) == "class not conform"

            setattr(self.bytesLogFileTagRemoved, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagRemoved.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileTagRemoved.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileTagRemoved.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagRemoved
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileTagRemoved.to_dict()
        checksum = self.bytesLogFileTagRemoved.checksum

        assert self.bytesLogFileTagRemoved.update("not_a_dict") == False
        assert self.bytesLogFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.bytesLogFileTagRemoved.from_dict("not_a_dict") == False
        assert self.bytesLogFileTagRemoved.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagRemoved.checksum == checksum

        with mock.patch.object(BytesFileTagRemoved, "to_dict", return_value=False):
            assert self.bytesLogFileTagRemoved.to_dict() == {}
        with mock.patch.object(BytesFileTagRemoved, "from_dict", return_value=False):
            assert self.bytesLogFileTagRemoved.from_dict(data) == False
        with mock.patch.object(BytesFileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileTagRemoved.check_attributes_conformity() == False

        self.bytesLogFileTagRemoved.lock()
        assert self.bytesLogFileTagRemoved.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagRemoved.from_dict(data) == False