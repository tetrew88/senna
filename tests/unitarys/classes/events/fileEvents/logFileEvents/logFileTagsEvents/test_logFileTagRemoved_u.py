"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagRemoved import *

class Test_logFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the LogFileTagRemoved

            attribute:
                logFileTagRemoved: class to test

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
        self.logFileTagRemoved = LogFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="logFileTagRemoved",
            event="log file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileTagRemoved",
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
        assert isinstance(self.logFileTagRemoved, LogFileTagRemoved)
        assert isinstance(self.logFileTagRemoved, FileTagsEvent)
        assert isinstance(self.logFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.logFileTagRemoved, LogFileEvent)
        assert isinstance(self.logFileTagRemoved, ClassEvent)
        assert isinstance(self.logFileTagRemoved, Event)
        assert isinstance(self.logFileTagRemoved, MainClass)
        assert isinstance(self.logFileTagRemoved, Exception)

        assert self.logFileTagRemoved.id == 1
        assert self.logFileTagRemoved.targetTag == "deprecated_tag"
        assert self.logFileTagRemoved.tagAction == "removed"
        assert self.logFileTagRemoved.targetFilePath == "data/report.log"
        assert self.logFileTagRemoved.targetFileName == "report.log"
        assert self.logFileTagRemoved.targetFileSize == 100
        assert self.logFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileTagRemoved.targetId == 42
        assert self.logFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.logFileTagRemoved.targetClassId == 10
        assert self.logFileTagRemoved.targetClassCode == 0x100
        assert self.logFileTagRemoved.eventType == "logFileTagRemoved"
        assert self.logFileTagRemoved.event == "log file tag removed"
        assert self.logFileTagRemoved.classType == "LogFileTagRemoved"
        assert self.logFileTagRemoved.className == "LogFileTagRemoved"
        assert self.logFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = LogFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "logFileTagsEvent"
        assert defaultFileTagRemoved.event == "log file tag removed"
        assert defaultFileTagRemoved.classType == "LogFileTagRemoved"
        assert defaultFileTagRemoved.className == "LogFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(LogFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(LogFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            LogFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            LogFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            LogFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileTagRemoved.to_dict()
        createdEvent = LogFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "logFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            LogFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileTagRemoved.to_json()
        createdEvent = LogFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.logFileTagRemoved.id
        assert createdEvent.targetTag == self.logFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.logFileTagRemoved.tagAction
        assert createdEvent.targetId == self.logFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            LogFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileTagRemoved.to_bytes()
        createdEvent = LogFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.logFileTagRemoved.id
        assert createdEvent.targetTag == self.logFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.logFileTagRemoved.tagAction
        assert createdEvent.targetId == self.logFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            LogFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileTagRemoved.set_target_from_file, self.logFileTagRemoved.set_target_from_instance):
            self.logFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileTagRemoved.targetId == 55
            assert self.logFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.logFileTagRemoved.targetClassName == "CustomFile"
            assert self.logFileTagRemoved.targetClassId == 12
            assert self.logFileTagRemoved.targetClassCode == 0x120
            assert self.logFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.logFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.logFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.logFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileTagRemoved.targetId == 55
            assert self.logFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.logFileTagRemoved.lock()
        assert self.logFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.logFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileTagRemoved.update({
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
        assert self.logFileTagRemoved.targetFilePath == "data/updated.log"
        assert self.logFileTagRemoved.targetFileName == "updated.log"
        assert self.logFileTagRemoved.targetFileSize == 88
        assert self.logFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileTagRemoved.targetId == 43
        assert self.logFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            event="log file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of log file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file tag removed event_identity",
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
                LogFileTagRemoved.__init_from_dict__(instance.to_dict()),
                LogFileTagRemoved.__init_from_json__(instance.to_json()),
                LogFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileTagRemoved, FileEvent)
        assert isinstance(self.logFileTagRemoved, FileTagsEvent)
        assert isinstance(self.logFileTagRemoved, FileTagRemoved)
        assert isinstance(self.logFileTagRemoved, LogFileEvent)
        assert isinstance(self.logFileTagRemoved, LogFileTagsEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileTagRemoved.set_target_from_file, self.logFileTagRemoved.set_target_from_instance):
            self.logFileTagRemoved.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.logFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.logFileTagRemoved.targetLogIsValid == True
            assert self.logFileTagRemoved.targetLogEntryCount == 2
            assert self.logFileTagRemoved.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileTagRemoved.targetLogIsValid == False
            assert self.logFileTagRemoved.targetLogEntryCount == 2
            assert self.logFileTagRemoved.targetLogDamagedLineCount == 1

            checksum = self.logFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.logFileTagRemoved.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileTagRemoved()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileTagRemoved(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileTagRemoved(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileTagRemoved(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileTagRemoved, attrName, newValue)
            assert getattr(self.logFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileTagRemoved, attrName, badValue)

            assert getattr(self.logFileTagRemoved, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileTagRemoved, attrName)
            assert getattr(self.logFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.logFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.logFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.logFileTagRemoved.check_attributes_conformity() == False
            assert self.logFileTagRemoved.to_dict() == {}
            assert str(self.logFileTagRemoved) == "class not conform"

            setattr(self.logFileTagRemoved, f"_{attrName}", goodValue)
            assert self.logFileTagRemoved.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileTagRemoved.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileTagRemoved.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileTagRemoved
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileTagRemoved.to_dict()
        checksum = self.logFileTagRemoved.checksum

        assert self.logFileTagRemoved.update("not_a_dict") == False
        assert self.logFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.logFileTagRemoved.from_dict("not_a_dict") == False
        assert self.logFileTagRemoved.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileTagRemoved.checksum == checksum

        with mock.patch.object(FileTagRemoved, "to_dict", return_value=False):
            assert self.logFileTagRemoved.to_dict() == {}
        with mock.patch.object(FileTagRemoved, "from_dict", return_value=False):
            assert self.logFileTagRemoved.from_dict(data) == False
        with mock.patch.object(FileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.logFileTagRemoved.check_attributes_conformity() == False

        self.logFileTagRemoved.lock()
        assert self.logFileTagRemoved.update({"targetLogIsValid": False}) == False
        assert self.logFileTagRemoved.from_dict(data) == False