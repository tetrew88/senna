"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileValidityChecked import *

class Test_logFileValidityChecked_u(unittest.TestCase):
    """
        testing class of the LogFileValidityChecked

            attribute:
                logFileValidityChecked: class to test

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
        self.logFileValidityChecked = LogFileValidityChecked(
            id=1,
            accessorName="debug_console",
            accessType="check",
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
            event="log file validity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileValidityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileValidityChecked",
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
        assert isinstance(self.logFileValidityChecked, LogFileValidityChecked)
        assert isinstance(self.logFileValidityChecked, LogFileAccessEvent)
        assert isinstance(self.logFileValidityChecked, ClassAccessEvent)
        assert isinstance(self.logFileValidityChecked, LogFileEvent)
        assert isinstance(self.logFileValidityChecked, ClassEvent)
        assert isinstance(self.logFileValidityChecked, Event)
        assert isinstance(self.logFileValidityChecked, MainClass)
        assert isinstance(self.logFileValidityChecked, Exception)

        assert self.logFileValidityChecked.id == 1
        assert self.logFileValidityChecked.accessorName == "debug_console"
        assert self.logFileValidityChecked.accessType == "check"
        assert self.logFileValidityChecked.targetFilePath == "data/report.log"
        assert self.logFileValidityChecked.targetFileName == "report.log"
        assert self.logFileValidityChecked.targetFileSize == 100
        assert self.logFileValidityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileValidityChecked.targetId == 42
        assert self.logFileValidityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileValidityChecked.eventType == "logFileAccessEvent"
        assert self.logFileValidityChecked.event == "log file validity checked"
        assert self.logFileValidityChecked.classType == "LogFileValidityChecked"
        assert self.logFileValidityChecked.className == "LogFileValidityChecked"
        assert self.logFileValidityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileValidityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "check"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileAccessEvent"
        assert defaultEvt.event == "log file validity checked"
        assert defaultEvt.classType == "LogFileValidityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileValidityChecked):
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
            LogFileValidityChecked(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileValidityChecked(accessType=123)
        with self.assertRaises(TypeError):
            LogFileValidityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileValidityChecked.to_dict()
        createdEvent = LogFileValidityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileValidityChecked)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileValidityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileValidityChecked.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileValidityChecked.to_json()
        createdEvent = LogFileValidityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileValidityChecked)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileValidityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileValidityChecked.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileValidityChecked.to_bytes()
        createdEvent = LogFileValidityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileValidityChecked)
        assert isinstance(createdEvent, LogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileValidityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileValidityChecked.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileValidityChecked.set_target_from_file, self.logFileValidityChecked.set_target_from_instance):
            self.logFileValidityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileValidityChecked.targetId == 55
            assert self.logFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.logFileValidityChecked.targetClassName == "CustomFile"
            assert self.logFileValidityChecked.targetClassId == 12
            assert self.logFileValidityChecked.targetClassCode == 0x120
            assert self.logFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.logFileValidityChecked.targetFileName == sourceFile.fileName
            assert self.logFileValidityChecked.targetFileSize == sourceFile.fileSize
            assert self.logFileValidityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileValidityChecked.targetId == 55
            assert self.logFileValidityChecked.targetFileSize == sourceFile.fileSize

        self.logFileValidityChecked.lock()
        assert self.logFileValidityChecked.set_target_from_file(sourceFile) == False
        assert self.logFileValidityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileValidityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileValidityChecked.update({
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
        assert self.logFileValidityChecked.targetFilePath == "data/updated.log"
        assert self.logFileValidityChecked.targetFileName == "updated.log"
        assert self.logFileValidityChecked.targetFileSize == 88
        assert self.logFileValidityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileValidityChecked.targetId == 43
        assert self.logFileValidityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileValidityChecked(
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
            event="log file validity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of log file validity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file validity checked event_identity",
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
                LogFileValidityChecked.__init_from_dict__(instance.to_dict()),
                LogFileValidityChecked.__init_from_json__(instance.to_json()),
                LogFileValidityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileValidityChecked, FileEvent)
        assert isinstance(self.logFileValidityChecked, FileAccessEvent)
        assert isinstance(self.logFileValidityChecked, LogFileEvent)
        assert isinstance(self.logFileValidityChecked, LogFileAccessEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileValidityChecked.set_target_from_file, self.logFileValidityChecked.set_target_from_instance):
            self.logFileValidityChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.logFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.logFileValidityChecked.targetLogIsValid == True
            assert self.logFileValidityChecked.targetLogEntryCount == 2
            assert self.logFileValidityChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileValidityChecked.targetLogIsValid == False
            assert self.logFileValidityChecked.targetLogEntryCount == 2
            assert self.logFileValidityChecked.targetLogDamagedLineCount == 1

            checksum = self.logFileValidityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.logFileValidityChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileValidityChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileValidityChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileValidityChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileValidityChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileValidityChecked, attrName, newValue)
            assert getattr(self.logFileValidityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileValidityChecked, attrName, badValue)

            assert getattr(self.logFileValidityChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileValidityChecked, attrName)
            assert getattr(self.logFileValidityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.logFileValidityChecked, f"_{attrName}", badValue)
            assert getattr(self.logFileValidityChecked, f"check_{attrName}_conformity")() == False
            assert self.logFileValidityChecked.check_attributes_conformity() == False
            assert self.logFileValidityChecked.to_dict() == {}
            assert str(self.logFileValidityChecked) == "class not conform"

            setattr(self.logFileValidityChecked, f"_{attrName}", goodValue)
            assert self.logFileValidityChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileValidityChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileValidityChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileValidityChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)