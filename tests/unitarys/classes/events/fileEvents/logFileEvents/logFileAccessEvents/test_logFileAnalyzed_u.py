"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAnalyzed import *

class Test_logFileAnalyzed_u(unittest.TestCase):
    """
        testing class of the LogFileAnalyzed

            attribute:
                logFileAnalyzed: class to test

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
        self.logFileAnalyzed = LogFileAnalyzed(
            id=1,
            accessorName="debug_console",
            accessType="analyze",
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
            eventType="logFileAccessEvent",
            event="log file analyzed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileAnalyzed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileAnalyzed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileAnalyzed, LogFileAnalyzed)
        assert isinstance(self.logFileAnalyzed, LogFileAccessEvent)
        assert isinstance(self.logFileAnalyzed, ClassAccessEvent)
        assert isinstance(self.logFileAnalyzed, LogFileEvent)
        assert isinstance(self.logFileAnalyzed, ClassEvent)
        assert isinstance(self.logFileAnalyzed, Event)
        assert isinstance(self.logFileAnalyzed, MainClass)
        assert isinstance(self.logFileAnalyzed, Exception)

        assert self.logFileAnalyzed.id == 1
        assert self.logFileAnalyzed.accessorName == "debug_console"
        assert self.logFileAnalyzed.accessType == "analyze"
        assert self.logFileAnalyzed.targetFilePath == "data/report.log"
        assert self.logFileAnalyzed.targetFileName == "report.log"
        assert self.logFileAnalyzed.targetFileSize == 100
        assert self.logFileAnalyzed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileAnalyzed.targetId == 42
        assert self.logFileAnalyzed.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileAnalyzed.eventType == "logFileAccessEvent"
        assert self.logFileAnalyzed.event == "log file analyzed"
        assert self.logFileAnalyzed.classType == "LogFileAnalyzed"
        assert self.logFileAnalyzed.className == "LogFileAnalyzed"
        assert self.logFileAnalyzed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileAnalyzed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "analyze"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileAccessEvent"
        assert defaultEvt.event == "log file analyzed"
        assert defaultEvt.classType == "LogFileAnalyzed"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileAnalyzed):
            raise defaultEvt
        with self.assertRaises(LogFileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileAnalyzed(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileAnalyzed(accessType=123)
        with self.assertRaises(TypeError):
            LogFileAnalyzed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileAnalyzed.to_dict()
        createdEvent = LogFileAnalyzed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileAnalyzed)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileAnalyzed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileAnalyzed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileAnalyzed.to_json()
        createdEvent = LogFileAnalyzed.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileAnalyzed)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileAnalyzed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileAnalyzed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileAnalyzed.to_bytes()
        createdEvent = LogFileAnalyzed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileAnalyzed)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileAnalyzed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileAnalyzed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileAnalyzed.set_target_from_file, self.logFileAnalyzed.set_target_from_instance):
            self.logFileAnalyzed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileAnalyzed.targetId == 55
            assert self.logFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.logFileAnalyzed.targetClassName == "CustomFile"
            assert self.logFileAnalyzed.targetClassId == 12
            assert self.logFileAnalyzed.targetClassCode == 0x120
            assert self.logFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.logFileAnalyzed.targetFileName == sourceFile.fileName
            assert self.logFileAnalyzed.targetFileSize == sourceFile.fileSize
            assert self.logFileAnalyzed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileAnalyzed.targetId == 55
            assert self.logFileAnalyzed.targetFileSize == sourceFile.fileSize

        self.logFileAnalyzed.lock()
        assert self.logFileAnalyzed.set_target_from_file(sourceFile) == False
        assert self.logFileAnalyzed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileAnalyzed.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileAnalyzed.update({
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
        assert self.logFileAnalyzed.targetFilePath == "data/updated.log"
        assert self.logFileAnalyzed.targetFileName == "updated.log"
        assert self.logFileAnalyzed.targetFileSize == 88
        assert self.logFileAnalyzed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileAnalyzed.targetId == 43
        assert self.logFileAnalyzed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileAnalyzed(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="fileAccessEvent_identity",
            event="log file analyzed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of log file analyzed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file analyzed event_identity",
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
                LogFileAnalyzed.__init_from_dict__(instance.to_dict()),
                LogFileAnalyzed.__init_from_json__(instance.to_json()),
                LogFileAnalyzed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileAnalyzed, FileEvent)
        assert isinstance(self.logFileAnalyzed, FileAccessEvent)
        assert isinstance(self.logFileAnalyzed, LogFileEvent)
        assert isinstance(self.logFileAnalyzed, LogFileAccessEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileAnalyzed.set_target_from_file, self.logFileAnalyzed.set_target_from_instance):
            self.logFileAnalyzed.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.logFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.logFileAnalyzed.targetLogIsValid == True
            assert self.logFileAnalyzed.targetLogEntryCount == 2
            assert self.logFileAnalyzed.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileAnalyzed.targetLogIsValid == False
            assert self.logFileAnalyzed.targetLogEntryCount == 2
            assert self.logFileAnalyzed.targetLogDamagedLineCount == 1

            checksum = self.logFileAnalyzed.checksum
            assert setTarget(basicFile) == False
            assert self.logFileAnalyzed.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileAnalyzed()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileAnalyzed(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileAnalyzed(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileAnalyzed(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileAnalyzed, attrName, newValue)
            assert getattr(self.logFileAnalyzed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileAnalyzed, attrName, badValue)

            assert getattr(self.logFileAnalyzed, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileAnalyzed, attrName)
            assert getattr(self.logFileAnalyzed, f"check_{attrName}_conformity")() == True

            setattr(self.logFileAnalyzed, f"_{attrName}", badValue)
            assert getattr(self.logFileAnalyzed, f"check_{attrName}_conformity")() == False
            assert self.logFileAnalyzed.check_attributes_conformity() == False
            assert self.logFileAnalyzed.to_dict() == {}
            assert str(self.logFileAnalyzed) == "class not conform"

            setattr(self.logFileAnalyzed, f"_{attrName}", goodValue)
            assert self.logFileAnalyzed.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileAnalyzed.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileAnalyzed.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileAnalyzed
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)