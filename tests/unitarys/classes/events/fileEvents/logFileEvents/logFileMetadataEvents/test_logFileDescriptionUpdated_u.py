"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileDescriptionUpdated import *

class Test_logFileDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the LogFileDescriptionUpdated

            attribute:
                logFileDescriptionUpdated: class to test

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
        self.logFileDescriptionUpdated = LogFileDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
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
            eventType="logFileMetadataEvent",
            event="log file description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileDescriptionUpdated, LogFileDescriptionUpdated)
        assert isinstance(self.logFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.logFileDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.logFileDescriptionUpdated, LogFileEvent)
        assert isinstance(self.logFileDescriptionUpdated, ClassEvent)
        assert isinstance(self.logFileDescriptionUpdated, Event)
        assert isinstance(self.logFileDescriptionUpdated, MainClass)
        assert isinstance(self.logFileDescriptionUpdated, Exception)

        assert self.logFileDescriptionUpdated.id == 1
        assert self.logFileDescriptionUpdated.metadataField == "description"
        assert self.logFileDescriptionUpdated.modifiedKeys == []
        assert self.logFileDescriptionUpdated.targetFilePath == "data/report.log"
        assert self.logFileDescriptionUpdated.targetFileName == "report.log"
        assert self.logFileDescriptionUpdated.targetFileSize == 100
        assert self.logFileDescriptionUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileDescriptionUpdated.targetId == 42
        assert self.logFileDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileDescriptionUpdated.eventType == "logFileMetadataEvent"
        assert self.logFileDescriptionUpdated.event == "log file description updated"
        assert self.logFileDescriptionUpdated.classType == "LogFileDescriptionUpdated"
        assert self.logFileDescriptionUpdated.className == "LogFileDescriptionUpdated"
        assert self.logFileDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileMetadataEvent"
        assert defaultEvt.event == "log file description updated"
        assert defaultEvt.classType == "LogFileDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileDescriptionUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileDescriptionUpdated.to_dict()
        createdEvent = LogFileDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileDescriptionUpdated.to_json()
        createdEvent = LogFileDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileDescriptionUpdated.to_bytes()
        createdEvent = LogFileDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileDescriptionUpdated.set_target_from_file, self.logFileDescriptionUpdated.set_target_from_instance):
            self.logFileDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileDescriptionUpdated.targetId == 55
            assert self.logFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileDescriptionUpdated.targetClassName == "CustomFile"
            assert self.logFileDescriptionUpdated.targetClassId == 12
            assert self.logFileDescriptionUpdated.targetClassCode == 0x120
            assert self.logFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileDescriptionUpdated.targetFileName == sourceFile.fileName
            assert self.logFileDescriptionUpdated.targetFileSize == sourceFile.fileSize
            assert self.logFileDescriptionUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileDescriptionUpdated.targetId == 55
            assert self.logFileDescriptionUpdated.targetFileSize == sourceFile.fileSize

        self.logFileDescriptionUpdated.lock()
        assert self.logFileDescriptionUpdated.set_target_from_file(sourceFile) == False
        assert self.logFileDescriptionUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileDescriptionUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileDescriptionUpdated.update({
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
        assert self.logFileDescriptionUpdated.targetFilePath == "data/updated.log"
        assert self.logFileDescriptionUpdated.targetFileName == "updated.log"
        assert self.logFileDescriptionUpdated.targetFileSize == 88
        assert self.logFileDescriptionUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileDescriptionUpdated.targetId == 43
        assert self.logFileDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            eventType="fileMetadataEvent_identity",
            event="log file description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDescriptionUpdated_identity",
            description="instance of log file description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file description updated event_identity",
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
                LogFileDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                LogFileDescriptionUpdated.__init_from_json__(instance.to_json()),
                LogFileDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileDescriptionUpdated, FileEvent)
        assert isinstance(self.logFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.logFileDescriptionUpdated, FileDescriptionUpdated)
        assert isinstance(self.logFileDescriptionUpdated, LogFileEvent)
        assert isinstance(self.logFileDescriptionUpdated, LogFileMetadataEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileDescriptionUpdated.set_target_from_file, self.logFileDescriptionUpdated.set_target_from_instance):
            self.logFileDescriptionUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileDescriptionUpdated.targetLogIsValid == True
            assert self.logFileDescriptionUpdated.targetLogEntryCount == 2
            assert self.logFileDescriptionUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileDescriptionUpdated.targetLogIsValid == False
            assert self.logFileDescriptionUpdated.targetLogEntryCount == 2
            assert self.logFileDescriptionUpdated.targetLogDamagedLineCount == 1

            checksum = self.logFileDescriptionUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.logFileDescriptionUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileDescriptionUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileDescriptionUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileDescriptionUpdated, attrName, newValue)
            assert getattr(self.logFileDescriptionUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileDescriptionUpdated, attrName, badValue)

            assert getattr(self.logFileDescriptionUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileDescriptionUpdated, attrName)
            assert getattr(self.logFileDescriptionUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.logFileDescriptionUpdated, f"_{attrName}", badValue)
            assert getattr(self.logFileDescriptionUpdated, f"check_{attrName}_conformity")() == False
            assert self.logFileDescriptionUpdated.check_attributes_conformity() == False
            assert self.logFileDescriptionUpdated.to_dict() == {}
            assert str(self.logFileDescriptionUpdated) == "class not conform"

            setattr(self.logFileDescriptionUpdated, f"_{attrName}", goodValue)
            assert self.logFileDescriptionUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileDescriptionUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileDescriptionUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileDescriptionUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileDescriptionUpdated.to_dict()
        checksum = self.logFileDescriptionUpdated.checksum

        assert self.logFileDescriptionUpdated.update("not_a_dict") == False
        assert self.logFileDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.logFileDescriptionUpdated.from_dict("not_a_dict") == False
        assert self.logFileDescriptionUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileDescriptionUpdated.checksum == checksum

        with mock.patch.object(FileDescriptionUpdated, "to_dict", return_value=False):
            assert self.logFileDescriptionUpdated.to_dict() == {}
        with mock.patch.object(FileDescriptionUpdated, "from_dict", return_value=False):
            assert self.logFileDescriptionUpdated.from_dict(data) == False
        with mock.patch.object(FileDescriptionUpdated, "check_attributes_conformity", return_value=False):
            assert self.logFileDescriptionUpdated.check_attributes_conformity() == False

        self.logFileDescriptionUpdated.lock()
        assert self.logFileDescriptionUpdated.update({"targetLogIsValid": False}) == False
        assert self.logFileDescriptionUpdated.from_dict(data) == False