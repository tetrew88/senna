"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileRead import *

class Test_logFileRead_u(unittest.TestCase):
    """
        testing class of the LogFileRead

            attribute:
                logFileRead: class to test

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
        self.logFileRead = LogFileRead(
            id=1,
            accessorName="debug_console",
            accessType="read",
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
            event="log file read",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileRead",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileRead",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileRead, LogFileRead)
        assert isinstance(self.logFileRead, FileAccessEvent)
        assert isinstance(self.logFileRead, ClassAccessEvent)
        assert isinstance(self.logFileRead, LogFileEvent)
        assert isinstance(self.logFileRead, ClassEvent)
        assert isinstance(self.logFileRead, Event)
        assert isinstance(self.logFileRead, MainClass)
        assert isinstance(self.logFileRead, Exception)

        assert self.logFileRead.id == 1
        assert self.logFileRead.accessorName == "debug_console"
        assert self.logFileRead.accessType == "read"
        assert self.logFileRead.targetFilePath == "data/report.log"
        assert self.logFileRead.targetFileName == "report.log"
        assert self.logFileRead.targetFileSize == 100
        assert self.logFileRead.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileRead.targetId == 42
        assert self.logFileRead.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileRead.eventType == "logFileAccessEvent"
        assert self.logFileRead.event == "log file read"
        assert self.logFileRead.classType == "LogFileRead"
        assert self.logFileRead.className == "LogFileRead"
        assert self.logFileRead.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileRead(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "read"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileAccessEvent"
        assert defaultEvt.event == "log file read"
        assert defaultEvt.classType == "LogFileRead"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileRead):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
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
            LogFileRead(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileRead(accessType=123)
        with self.assertRaises(TypeError):
            LogFileRead(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileRead.to_dict()
        createdEvent = LogFileRead.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRead.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileRead.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileRead.to_json()
        createdEvent = LogFileRead.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRead.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileRead.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileRead.to_bytes()
        createdEvent = LogFileRead.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileRead.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileRead.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileRead.set_target_from_file, self.logFileRead.set_target_from_instance):
            self.logFileRead.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileRead.targetId == 55
            assert self.logFileRead.targetClassUuid == sourceFile.uuid
            assert self.logFileRead.targetClassName == "CustomFile"
            assert self.logFileRead.targetClassId == 12
            assert self.logFileRead.targetClassCode == 0x120
            assert self.logFileRead.targetFilePath == sourceFile.filePath
            assert self.logFileRead.targetFileName == sourceFile.fileName
            assert self.logFileRead.targetFileSize == sourceFile.fileSize
            assert self.logFileRead.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileRead.targetId == 55
            assert self.logFileRead.targetFileSize == sourceFile.fileSize

        self.logFileRead.lock()
        assert self.logFileRead.set_target_from_file(sourceFile) == False
        assert self.logFileRead.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileRead.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileRead.update({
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
        assert self.logFileRead.targetFilePath == "data/updated.log"
        assert self.logFileRead.targetFileName == "updated.log"
        assert self.logFileRead.targetFileSize == 88
        assert self.logFileRead.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileRead.targetId == 43
        assert self.logFileRead.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileRead(
            accessorName="_identity",
            accessType="read_identity",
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
            event="log file read_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRead_identity",
            description="instance of log file read event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRead_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file read event_identity",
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
                LogFileRead.__init_from_dict__(instance.to_dict()),
                LogFileRead.__init_from_json__(instance.to_json()),
                LogFileRead.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileRead, FileEvent)
        assert isinstance(self.logFileRead, FileAccessEvent)
        assert isinstance(self.logFileRead, FileRead)
        assert isinstance(self.logFileRead, LogFileEvent)
        assert isinstance(self.logFileRead, LogFileAccessEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileRead.set_target_from_file, self.logFileRead.set_target_from_instance):
            self.logFileRead.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileRead.targetClassUuid == sourceFile.uuid
            assert self.logFileRead.targetFilePath == sourceFile.filePath
            assert self.logFileRead.targetLogIsValid == True
            assert self.logFileRead.targetLogEntryCount == 2
            assert self.logFileRead.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileRead.targetLogIsValid == False
            assert self.logFileRead.targetLogEntryCount == 2
            assert self.logFileRead.targetLogDamagedLineCount == 1

            checksum = self.logFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.logFileRead.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileRead()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileRead(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileRead(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileRead(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileRead, attrName, newValue)
            assert getattr(self.logFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileRead, attrName, badValue)

            assert getattr(self.logFileRead, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileRead, attrName)
            assert getattr(self.logFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.logFileRead, f"_{attrName}", badValue)
            assert getattr(self.logFileRead, f"check_{attrName}_conformity")() == False
            assert self.logFileRead.check_attributes_conformity() == False
            assert self.logFileRead.to_dict() == {}
            assert str(self.logFileRead) == "class not conform"

            setattr(self.logFileRead, f"_{attrName}", goodValue)
            assert self.logFileRead.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileRead.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileRead.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileRead
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileRead.to_dict()
        checksum = self.logFileRead.checksum

        assert self.logFileRead.update("not_a_dict") == False
        assert self.logFileRead.update({"unknownKey": 1}) == False
        assert self.logFileRead.from_dict("not_a_dict") == False
        assert self.logFileRead.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileRead.checksum == checksum

        with mock.patch.object(FileRead, "to_dict", return_value=False):
            assert self.logFileRead.to_dict() == {}
        with mock.patch.object(FileRead, "from_dict", return_value=False):
            assert self.logFileRead.from_dict(data) == False
        with mock.patch.object(FileRead, "check_attributes_conformity", return_value=False):
            assert self.logFileRead.check_attributes_conformity() == False

        self.logFileRead.lock()
        assert self.logFileRead.update({"targetLogIsValid": False}) == False
        assert self.logFileRead.from_dict(data) == False