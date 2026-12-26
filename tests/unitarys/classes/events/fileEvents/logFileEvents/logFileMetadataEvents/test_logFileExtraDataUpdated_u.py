"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileExtraDataUpdated import *

class Test_logFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the LogFileExtraDataUpdated

            attribute:
                logFileExtraDataUpdated: class to test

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
        self.logFileExtraDataUpdated = LogFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="log file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileExtraDataUpdated, LogFileExtraDataUpdated)
        assert isinstance(self.logFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.logFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.logFileExtraDataUpdated, LogFileEvent)
        assert isinstance(self.logFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.logFileExtraDataUpdated, Event)
        assert isinstance(self.logFileExtraDataUpdated, MainClass)
        assert isinstance(self.logFileExtraDataUpdated, Exception)

        assert self.logFileExtraDataUpdated.id == 1
        assert self.logFileExtraDataUpdated.metadataField == "extraData"
        assert self.logFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.logFileExtraDataUpdated.targetFilePath == "data/report.log"
        assert self.logFileExtraDataUpdated.targetFileName == "report.log"
        assert self.logFileExtraDataUpdated.targetFileSize == 100
        assert self.logFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileExtraDataUpdated.targetId == 42
        assert self.logFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.logFileExtraDataUpdated.targetClassId == 10
        assert self.logFileExtraDataUpdated.targetClassCode == 0x100
        assert self.logFileExtraDataUpdated.eventType == "logFileMetadataEvent"
        assert self.logFileExtraDataUpdated.event == "log file extra data updated"
        assert self.logFileExtraDataUpdated.classType == "LogFileExtraDataUpdated"
        assert self.logFileExtraDataUpdated.className == "LogFileExtraDataUpdated"
        assert self.logFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "logFileMetadataEvent"
        assert defaultEvt.event == "log file extra data updated"
        assert defaultEvt.classType == "LogFileExtraDataUpdated"
        assert defaultEvt.className == "LogFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileExtraDataUpdated):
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
            LogFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileExtraDataUpdated.to_dict()
        createdEvent = LogFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileExtraDataUpdated)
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
            LogFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileExtraDataUpdated.to_json()
        createdEvent = LogFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.logFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.logFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.logFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileExtraDataUpdated.to_bytes()
        createdEvent = LogFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.logFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.logFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.logFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileExtraDataUpdated.set_target_from_file, self.logFileExtraDataUpdated.set_target_from_instance):
            self.logFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileExtraDataUpdated.targetId == 55
            assert self.logFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.logFileExtraDataUpdated.targetClassId == 12
            assert self.logFileExtraDataUpdated.targetClassCode == 0x120
            assert self.logFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.logFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.logFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileExtraDataUpdated.targetId == 55
            assert self.logFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.logFileExtraDataUpdated.lock()
        assert self.logFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.logFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileExtraDataUpdated.update({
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
        assert self.logFileExtraDataUpdated.targetFilePath == "data/updated.log"
        assert self.logFileExtraDataUpdated.targetFileName == "updated.log"
        assert self.logFileExtraDataUpdated.targetFileSize == 88
        assert self.logFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileExtraDataUpdated.targetId == 43
        assert self.logFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="log file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of log file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file extra data updated event_identity",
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
                LogFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                LogFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                LogFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileExtraDataUpdated, FileEvent)
        assert isinstance(self.logFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.logFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.logFileExtraDataUpdated, LogFileEvent)
        assert isinstance(self.logFileExtraDataUpdated, LogFileMetadataEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileExtraDataUpdated.set_target_from_file, self.logFileExtraDataUpdated.set_target_from_instance):
            self.logFileExtraDataUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileExtraDataUpdated.targetLogIsValid == True
            assert self.logFileExtraDataUpdated.targetLogEntryCount == 2
            assert self.logFileExtraDataUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileExtraDataUpdated.targetLogIsValid == False
            assert self.logFileExtraDataUpdated.targetLogEntryCount == 2
            assert self.logFileExtraDataUpdated.targetLogDamagedLineCount == 1

            checksum = self.logFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.logFileExtraDataUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileExtraDataUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileExtraDataUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.logFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.logFileExtraDataUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileExtraDataUpdated, attrName)
            assert getattr(self.logFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.logFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.logFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.logFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.logFileExtraDataUpdated.to_dict() == {}
            assert str(self.logFileExtraDataUpdated) == "class not conform"

            setattr(self.logFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.logFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileExtraDataUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileExtraDataUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileExtraDataUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileExtraDataUpdated.to_dict()
        checksum = self.logFileExtraDataUpdated.checksum

        assert self.logFileExtraDataUpdated.update("not_a_dict") == False
        assert self.logFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.logFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.logFileExtraDataUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(FileExtraDataUpdated, "to_dict", return_value=False):
            assert self.logFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(FileExtraDataUpdated, "from_dict", return_value=False):
            assert self.logFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(FileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.logFileExtraDataUpdated.check_attributes_conformity() == False

        self.logFileExtraDataUpdated.lock()
        assert self.logFileExtraDataUpdated.update({"targetLogIsValid": False}) == False
        assert self.logFileExtraDataUpdated.from_dict(data) == False