"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFilePathUpdated import *

class Test_logFilePathUpdated_u(unittest.TestCase):
    """
        testing class of the LogFilePathUpdated

            attribute:
                logFilePathUpdated: class to test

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
        self.logFilePathUpdated = LogFilePathUpdated(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            event="log file path updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFilePathUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFilePathUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFilePathUpdated, LogFilePathUpdated)
        assert isinstance(self.logFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.logFilePathUpdated, ClassMetadataEvent)
        assert isinstance(self.logFilePathUpdated, LogFileEvent)
        assert isinstance(self.logFilePathUpdated, ClassEvent)
        assert isinstance(self.logFilePathUpdated, Event)
        assert isinstance(self.logFilePathUpdated, MainClass)
        assert isinstance(self.logFilePathUpdated, Exception)

        assert self.logFilePathUpdated.id == 1
        assert self.logFilePathUpdated.metadataField == "filePath"
        assert self.logFilePathUpdated.modifiedKeys == ["filePath"]
        assert self.logFilePathUpdated.targetFilePath == "data/report.log"
        assert self.logFilePathUpdated.targetFileName == "report.log"
        assert self.logFilePathUpdated.targetFileSize == 100
        assert self.logFilePathUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFilePathUpdated.targetId == 42
        assert self.logFilePathUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFilePathUpdated.targetClassName == "TestTargetFile"
        assert self.logFilePathUpdated.targetClassId == 10
        assert self.logFilePathUpdated.targetClassCode == 0x100
        assert self.logFilePathUpdated.eventType == "logFileMetadataEvent"
        assert self.logFilePathUpdated.event == "log file path updated"
        assert self.logFilePathUpdated.classType == "LogFilePathUpdated"
        assert self.logFilePathUpdated.className == "LogFilePathUpdated"
        assert self.logFilePathUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFilePathUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "filePath"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "logFileMetadataEvent"
        assert defaultEvt.event == "log file path updated"
        assert defaultEvt.classType == "LogFilePathUpdated"
        assert defaultEvt.className == "LogFilePathUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFilePathUpdated):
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
            LogFilePathUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            LogFilePathUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            LogFilePathUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFilePathUpdated.to_dict()
        createdEvent = LogFilePathUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "logFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFilePathUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFilePathUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFilePathUpdated.to_json()
        createdEvent = LogFilePathUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.logFilePathUpdated.id
        assert createdEvent.metadataField == self.logFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.logFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFilePathUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFilePathUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFilePathUpdated.to_bytes()
        createdEvent = LogFilePathUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.logFilePathUpdated.id
        assert createdEvent.metadataField == self.logFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.logFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFilePathUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFilePathUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFilePathUpdated.set_target_from_file, self.logFilePathUpdated.set_target_from_instance):
            self.logFilePathUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFilePathUpdated.targetId == 55
            assert self.logFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFilePathUpdated.targetClassName == "CustomFile"
            assert self.logFilePathUpdated.targetClassId == 12
            assert self.logFilePathUpdated.targetClassCode == 0x120
            assert self.logFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.logFilePathUpdated.targetFileName == sourceFile.fileName
            assert self.logFilePathUpdated.targetFileSize == sourceFile.fileSize
            assert self.logFilePathUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFilePathUpdated.targetId == 55
            assert self.logFilePathUpdated.targetFileSize == sourceFile.fileSize

        self.logFilePathUpdated.lock()
        assert self.logFilePathUpdated.set_target_from_file(sourceFile) == False
        assert self.logFilePathUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFilePathUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFilePathUpdated.update({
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
        assert self.logFilePathUpdated.targetFilePath == "data/updated.log"
        assert self.logFilePathUpdated.targetFileName == "updated.log"
        assert self.logFilePathUpdated.targetFileSize == 88
        assert self.logFilePathUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFilePathUpdated.targetId == 43
        assert self.logFilePathUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFilePathUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            event="log file path updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of log file path updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file path updated event_identity",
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
                LogFilePathUpdated.__init_from_dict__(instance.to_dict()),
                LogFilePathUpdated.__init_from_json__(instance.to_json()),
                LogFilePathUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFilePathUpdated, FileEvent)
        assert isinstance(self.logFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.logFilePathUpdated, FilePathUpdated)
        assert isinstance(self.logFilePathUpdated, LogFileEvent)
        assert isinstance(self.logFilePathUpdated, LogFileMetadataEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFilePathUpdated.set_target_from_file, self.logFilePathUpdated.set_target_from_instance):
            self.logFilePathUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.logFilePathUpdated.targetLogIsValid == True
            assert self.logFilePathUpdated.targetLogEntryCount == 2
            assert self.logFilePathUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFilePathUpdated.targetLogIsValid == False
            assert self.logFilePathUpdated.targetLogEntryCount == 2
            assert self.logFilePathUpdated.targetLogDamagedLineCount == 1

            checksum = self.logFilePathUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.logFilePathUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFilePathUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFilePathUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFilePathUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFilePathUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFilePathUpdated, attrName, newValue)
            assert getattr(self.logFilePathUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFilePathUpdated, attrName, badValue)

            assert getattr(self.logFilePathUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFilePathUpdated, attrName)
            assert getattr(self.logFilePathUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.logFilePathUpdated, f"_{attrName}", badValue)
            assert getattr(self.logFilePathUpdated, f"check_{attrName}_conformity")() == False
            assert self.logFilePathUpdated.check_attributes_conformity() == False
            assert self.logFilePathUpdated.to_dict() == {}
            assert str(self.logFilePathUpdated) == "class not conform"

            setattr(self.logFilePathUpdated, f"_{attrName}", goodValue)
            assert self.logFilePathUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFilePathUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFilePathUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFilePathUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFilePathUpdated.to_dict()
        checksum = self.logFilePathUpdated.checksum

        assert self.logFilePathUpdated.update("not_a_dict") == False
        assert self.logFilePathUpdated.update({"unknownKey": 1}) == False
        assert self.logFilePathUpdated.from_dict("not_a_dict") == False
        assert self.logFilePathUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFilePathUpdated.checksum == checksum

        with mock.patch.object(FilePathUpdated, "to_dict", return_value=False):
            assert self.logFilePathUpdated.to_dict() == {}
        with mock.patch.object(FilePathUpdated, "from_dict", return_value=False):
            assert self.logFilePathUpdated.from_dict(data) == False
        with mock.patch.object(FilePathUpdated, "check_attributes_conformity", return_value=False):
            assert self.logFilePathUpdated.check_attributes_conformity() == False

        self.logFilePathUpdated.lock()
        assert self.logFilePathUpdated.update({"targetLogIsValid": False}) == False
        assert self.logFilePathUpdated.from_dict(data) == False