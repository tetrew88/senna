"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagAdded import *

class Test_logFileTagAdded_u(unittest.TestCase):
    """
        testing class of the LogFileTagAdded

            attribute:
                logFileTagAdded: class to test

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
        self.logFileTagAdded = LogFileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="logFileTagAdded",
            event="log file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileTagAdded, LogFileTagAdded)
        assert isinstance(self.logFileTagAdded, FileTagsEvent)
        assert isinstance(self.logFileTagAdded, ClassTagsEvent)
        assert isinstance(self.logFileTagAdded, LogFileEvent)
        assert isinstance(self.logFileTagAdded, ClassEvent)
        assert isinstance(self.logFileTagAdded, Event)
        assert isinstance(self.logFileTagAdded, MainClass)
        assert isinstance(self.logFileTagAdded, Exception)

        assert self.logFileTagAdded.id == 1
        assert self.logFileTagAdded.targetTag == "production_ready"
        assert self.logFileTagAdded.tagAction == "added"
        assert self.logFileTagAdded.targetFilePath == "data/report.log"
        assert self.logFileTagAdded.targetFileName == "report.log"
        assert self.logFileTagAdded.targetFileSize == 100
        assert self.logFileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileTagAdded.targetId == 42
        assert self.logFileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileTagAdded.targetClassName == "TestTargetFile"
        assert self.logFileTagAdded.targetClassId == 10
        assert self.logFileTagAdded.targetClassCode == 0x100
        assert self.logFileTagAdded.eventType == "logFileTagAdded"
        assert self.logFileTagAdded.event == "log file tag added"
        assert self.logFileTagAdded.classType == "LogFileTagAdded"
        assert self.logFileTagAdded.className == "LogFileTagAdded"
        assert self.logFileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = LogFileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "logFileTagsEvent"
        assert defaultFileTagAdded.event == "log file tag added"
        assert defaultFileTagAdded.classType == "LogFileTagAdded"
        assert defaultFileTagAdded.className == "LogFileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(LogFileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(LogFileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            LogFileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            LogFileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            LogFileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileTagAdded.to_dict()
        createdEvent = LogFileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileTagAdded)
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
        assert createdEvent.eventType == "logFileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            LogFileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileTagAdded.to_json()
        createdEvent = LogFileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.logFileTagAdded.id
        assert createdEvent.targetTag == self.logFileTagAdded.targetTag
        assert createdEvent.tagAction == self.logFileTagAdded.tagAction
        assert createdEvent.targetId == self.logFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            LogFileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileTagAdded.to_bytes()
        createdEvent = LogFileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.logFileTagAdded.id
        assert createdEvent.targetTag == self.logFileTagAdded.targetTag
        assert createdEvent.tagAction == self.logFileTagAdded.tagAction
        assert createdEvent.targetId == self.logFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            LogFileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileTagAdded.set_target_from_file, self.logFileTagAdded.set_target_from_instance):
            self.logFileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileTagAdded.targetId == 55
            assert self.logFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.logFileTagAdded.targetClassName == "CustomFile"
            assert self.logFileTagAdded.targetClassId == 12
            assert self.logFileTagAdded.targetClassCode == 0x120
            assert self.logFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.logFileTagAdded.targetFileName == sourceFile.fileName
            assert self.logFileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.logFileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileTagAdded.targetId == 55
            assert self.logFileTagAdded.targetFileSize == sourceFile.fileSize

        self.logFileTagAdded.lock()
        assert self.logFileTagAdded.set_target_from_file(sourceFile) == False
        assert self.logFileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileTagAdded.update({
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
        assert self.logFileTagAdded.targetFilePath == "data/updated.log"
        assert self.logFileTagAdded.targetFileName == "updated.log"
        assert self.logFileTagAdded.targetFileSize == 88
        assert self.logFileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileTagAdded.targetId == 43
        assert self.logFileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="log file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of log file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file tag added event_identity",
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
                LogFileTagAdded.__init_from_dict__(instance.to_dict()),
                LogFileTagAdded.__init_from_json__(instance.to_json()),
                LogFileTagAdded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileTagAdded, FileEvent)
        assert isinstance(self.logFileTagAdded, FileTagsEvent)
        assert isinstance(self.logFileTagAdded, FileTagAdded)
        assert isinstance(self.logFileTagAdded, LogFileEvent)
        assert isinstance(self.logFileTagAdded, LogFileTagsEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileTagAdded.set_target_from_file, self.logFileTagAdded.set_target_from_instance):
            self.logFileTagAdded.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.logFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.logFileTagAdded.targetLogIsValid == True
            assert self.logFileTagAdded.targetLogEntryCount == 2
            assert self.logFileTagAdded.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileTagAdded.targetLogIsValid == False
            assert self.logFileTagAdded.targetLogEntryCount == 2
            assert self.logFileTagAdded.targetLogDamagedLineCount == 1

            checksum = self.logFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.logFileTagAdded.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileTagAdded()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileTagAdded(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileTagAdded(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileTagAdded(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileTagAdded, attrName, newValue)
            assert getattr(self.logFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileTagAdded, attrName, badValue)

            assert getattr(self.logFileTagAdded, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileTagAdded, attrName)
            assert getattr(self.logFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.logFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.logFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.logFileTagAdded.check_attributes_conformity() == False
            assert self.logFileTagAdded.to_dict() == {}
            assert str(self.logFileTagAdded) == "class not conform"

            setattr(self.logFileTagAdded, f"_{attrName}", goodValue)
            assert self.logFileTagAdded.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileTagAdded.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileTagAdded.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileTagAdded
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileTagAdded.to_dict()
        checksum = self.logFileTagAdded.checksum

        assert self.logFileTagAdded.update("not_a_dict") == False
        assert self.logFileTagAdded.update({"unknownKey": 1}) == False
        assert self.logFileTagAdded.from_dict("not_a_dict") == False
        assert self.logFileTagAdded.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileTagAdded.checksum == checksum

        with mock.patch.object(FileTagAdded, "to_dict", return_value=False):
            assert self.logFileTagAdded.to_dict() == {}
        with mock.patch.object(FileTagAdded, "from_dict", return_value=False):
            assert self.logFileTagAdded.from_dict(data) == False
        with mock.patch.object(FileTagAdded, "check_attributes_conformity", return_value=False):
            assert self.logFileTagAdded.check_attributes_conformity() == False

        self.logFileTagAdded.lock()
        assert self.logFileTagAdded.update({"targetLogIsValid": False}) == False
        assert self.logFileTagAdded.from_dict(data) == False