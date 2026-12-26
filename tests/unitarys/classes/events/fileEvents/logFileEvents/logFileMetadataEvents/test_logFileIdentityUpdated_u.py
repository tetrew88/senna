"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileIdentityUpdated import *

class Test_logFileIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the LogFileIdentityUpdated

            attribute:
                logFileIdentityUpdated: class to test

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
        self.logFileIdentityUpdated = LogFileIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="log file identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileIdentityUpdated, LogFileIdentityUpdated)
        assert isinstance(self.logFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.logFileIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.logFileIdentityUpdated, LogFileEvent)
        assert isinstance(self.logFileIdentityUpdated, ClassEvent)
        assert isinstance(self.logFileIdentityUpdated, Event)
        assert isinstance(self.logFileIdentityUpdated, MainClass)
        assert isinstance(self.logFileIdentityUpdated, Exception)

        assert self.logFileIdentityUpdated.id == 1
        assert self.logFileIdentityUpdated.metadataField == "identity"
        assert self.logFileIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.logFileIdentityUpdated.targetFilePath == "data/report.log"
        assert self.logFileIdentityUpdated.targetFileName == "report.log"
        assert self.logFileIdentityUpdated.targetFileSize == 100
        assert self.logFileIdentityUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileIdentityUpdated.targetId == 42
        assert self.logFileIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileIdentityUpdated.eventType == "logFileMetadataEvent"
        assert self.logFileIdentityUpdated.event == "log file identity updated"
        assert self.logFileIdentityUpdated.classType == "LogFileIdentityUpdated"
        assert self.logFileIdentityUpdated.className == "LogFileIdentityUpdated"
        assert self.logFileIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileMetadataEvent"
        assert defaultEvt.event == "log file identity updated"
        assert defaultEvt.classType == "LogFileIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileIdentityUpdated):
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
            LogFileIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            LogFileIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            LogFileIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileIdentityUpdated.to_dict()
        createdEvent = LogFileIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileIdentityUpdated.to_json()
        createdEvent = LogFileIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileIdentityUpdated.to_bytes()
        createdEvent = LogFileIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileIdentityUpdated.set_target_from_file, self.logFileIdentityUpdated.set_target_from_instance):
            self.logFileIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileIdentityUpdated.targetId == 55
            assert self.logFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileIdentityUpdated.targetClassName == "CustomFile"
            assert self.logFileIdentityUpdated.targetClassId == 12
            assert self.logFileIdentityUpdated.targetClassCode == 0x120
            assert self.logFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileIdentityUpdated.targetFileName == sourceFile.fileName
            assert self.logFileIdentityUpdated.targetFileSize == sourceFile.fileSize
            assert self.logFileIdentityUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileIdentityUpdated.targetId == 55
            assert self.logFileIdentityUpdated.targetFileSize == sourceFile.fileSize

        self.logFileIdentityUpdated.lock()
        assert self.logFileIdentityUpdated.set_target_from_file(sourceFile) == False
        assert self.logFileIdentityUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileIdentityUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileIdentityUpdated.update({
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
        assert self.logFileIdentityUpdated.targetFilePath == "data/updated.log"
        assert self.logFileIdentityUpdated.targetFileName == "updated.log"
        assert self.logFileIdentityUpdated.targetFileSize == 88
        assert self.logFileIdentityUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileIdentityUpdated.targetId == 43
        assert self.logFileIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="log file identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileIdentityUpdated_identity",
            description="instance of log file identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file identity updated event_identity",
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
                LogFileIdentityUpdated.__init_from_dict__(instance.to_dict()),
                LogFileIdentityUpdated.__init_from_json__(instance.to_json()),
                LogFileIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileIdentityUpdated, FileEvent)
        assert isinstance(self.logFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.logFileIdentityUpdated, FileIdentityUpdated)
        assert isinstance(self.logFileIdentityUpdated, LogFileEvent)
        assert isinstance(self.logFileIdentityUpdated, LogFileMetadataEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileIdentityUpdated.set_target_from_file, self.logFileIdentityUpdated.set_target_from_instance):
            self.logFileIdentityUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.logFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.logFileIdentityUpdated.targetLogIsValid == True
            assert self.logFileIdentityUpdated.targetLogEntryCount == 2
            assert self.logFileIdentityUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileIdentityUpdated.targetLogIsValid == False
            assert self.logFileIdentityUpdated.targetLogEntryCount == 2
            assert self.logFileIdentityUpdated.targetLogDamagedLineCount == 1

            checksum = self.logFileIdentityUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.logFileIdentityUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileIdentityUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileIdentityUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileIdentityUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileIdentityUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileIdentityUpdated, attrName, newValue)
            assert getattr(self.logFileIdentityUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileIdentityUpdated, attrName, badValue)

            assert getattr(self.logFileIdentityUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileIdentityUpdated, attrName)
            assert getattr(self.logFileIdentityUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.logFileIdentityUpdated, f"_{attrName}", badValue)
            assert getattr(self.logFileIdentityUpdated, f"check_{attrName}_conformity")() == False
            assert self.logFileIdentityUpdated.check_attributes_conformity() == False
            assert self.logFileIdentityUpdated.to_dict() == {}
            assert str(self.logFileIdentityUpdated) == "class not conform"

            setattr(self.logFileIdentityUpdated, f"_{attrName}", goodValue)
            assert self.logFileIdentityUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileIdentityUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileIdentityUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileIdentityUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileIdentityUpdated.to_dict()
        checksum = self.logFileIdentityUpdated.checksum

        assert self.logFileIdentityUpdated.update("not_a_dict") == False
        assert self.logFileIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.logFileIdentityUpdated.from_dict("not_a_dict") == False
        assert self.logFileIdentityUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileIdentityUpdated.checksum == checksum

        with mock.patch.object(FileIdentityUpdated, "to_dict", return_value=False):
            assert self.logFileIdentityUpdated.to_dict() == {}
        with mock.patch.object(FileIdentityUpdated, "from_dict", return_value=False):
            assert self.logFileIdentityUpdated.from_dict(data) == False
        with mock.patch.object(FileIdentityUpdated, "check_attributes_conformity", return_value=False):
            assert self.logFileIdentityUpdated.check_attributes_conformity() == False

        self.logFileIdentityUpdated.lock()
        assert self.logFileIdentityUpdated.update({"targetLogIsValid": False}) == False
        assert self.logFileIdentityUpdated.from_dict(data) == False