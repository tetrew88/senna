"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWriteEvent import *

class Test_jsonLogFileWriteEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileWriteEvent

            attribute:
                jsonLogFileWriteEvent: class to test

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
        self.jsonLogFileWriteEvent = JsonLogFileWriteEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileWriteEvent",
            event="json log file write event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileWriteEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileWriteEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileWriteEvent, JsonLogFileWriteEvent)
        assert isinstance(self.jsonLogFileWriteEvent, FileOperationEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileWriteEvent, ClassEvent)
        assert isinstance(self.jsonLogFileWriteEvent, Event)
        assert isinstance(self.jsonLogFileWriteEvent, MainClass)
        assert isinstance(self.jsonLogFileWriteEvent, Exception)

        assert self.jsonLogFileWriteEvent.id == 1
        assert self.jsonLogFileWriteEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileWriteEvent.fileAction == "write"
        assert self.jsonLogFileWriteEvent.targetFileSize == 100
        assert self.jsonLogFileWriteEvent.targetFileName == "report.log"
        assert self.jsonLogFileWriteEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileWriteEvent.targetId == 42
        assert self.jsonLogFileWriteEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileWriteEvent.eventType == "jsonLogFileWriteEvent"
        assert self.jsonLogFileWriteEvent.event == "json log file write event"
        assert self.jsonLogFileWriteEvent.classType == "JsonLogFileWriteEvent"
        assert self.jsonLogFileWriteEvent.className == "JsonLogFileWriteEvent"
        assert self.jsonLogFileWriteEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileWriteEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileWriteEvent"
        assert defaultEvt.event == "json log file write event"
        assert defaultEvt.classType == "JsonLogFileWriteEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileWriteEvent.to_dict()
        createdEvent = JsonLogFileWriteEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileWriteEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileWriteEvent.to_json()
        createdEvent = JsonLogFileWriteEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileWriteEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileWriteEvent.to_bytes()
        createdEvent = JsonLogFileWriteEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileWriteEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileWriteEvent.set_target_from_file, self.jsonLogFileWriteEvent.set_target_from_instance):
            self.jsonLogFileWriteEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileWriteEvent.targetId == 55
            assert self.jsonLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileWriteEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileWriteEvent.targetClassId == 12
            assert self.jsonLogFileWriteEvent.targetClassCode == 0x120
            assert self.jsonLogFileWriteEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileWriteEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileWriteEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileWriteEvent.lock()
        assert self.jsonLogFileWriteEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileWriteEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileWriteEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileWriteEvent.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonLogFileWriteEvent.targetFileSize == 88
        assert self.jsonLogFileWriteEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileWriteEvent.targetFileName == "updated.log"
        assert self.jsonLogFileWriteEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileWriteEvent.targetId == 43
        assert self.jsonLogFileWriteEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileWriteEvent(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="json log file write event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWriteEvent_identity",
            description="instance of json log file write event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file write event_identity",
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
                JsonLogFileWriteEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileWriteEvent.__init_from_json__(instance.to_json()),
                JsonLogFileWriteEvent.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileWriteEvent, FileEvent)
        assert isinstance(self.jsonLogFileWriteEvent, FileOperationEvent)
        assert isinstance(self.jsonLogFileWriteEvent, FileWriteEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonFileWriteEvent)
        assert isinstance(self.jsonLogFileWriteEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileWriteEvent, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileWriteEvent, LogFileWriteEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileWriteEvent, JsonLogFileOperationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileWriteEvent.set_target_from_file, self.jsonLogFileWriteEvent.set_target_from_instance):
            self.jsonLogFileWriteEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileWriteEvent.targetJsonIsValid == True
            assert self.jsonLogFileWriteEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileWriteEvent.targetJsonLength == 2

            checksum = self.jsonLogFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileWriteEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileWriteEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileWriteEvent, attrName, newValue)
            assert getattr(self.jsonLogFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileWriteEvent, attrName, badValue)

            assert getattr(self.jsonLogFileWriteEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileWriteEvent, attrName)
            assert getattr(self.jsonLogFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileWriteEvent.check_attributes_conformity() == False
            assert self.jsonLogFileWriteEvent.to_dict() == {}
            assert str(self.jsonLogFileWriteEvent) == "class not conform"

            setattr(self.jsonLogFileWriteEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileWriteEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileWriteEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileWriteEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileWriteEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.jsonLogFileWriteEvent.set_target_from_file, self.jsonLogFileWriteEvent.set_target_from_instance):
            self.jsonLogFileWriteEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileWriteEvent.targetLogIsValid == True
            assert self.jsonLogFileWriteEvent.targetLogEntryCount == 2
            assert self.jsonLogFileWriteEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileWriteEvent.targetLogIsValid == False
            assert self.jsonLogFileWriteEvent.targetLogEntryCount == 2
            assert self.jsonLogFileWriteEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileWriteEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileWriteEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileWriteEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileWriteEvent, attrName, newValue)
            assert getattr(self.jsonLogFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileWriteEvent, attrName, badValue)

            assert getattr(self.jsonLogFileWriteEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileWriteEvent, attrName)
            assert getattr(self.jsonLogFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileWriteEvent.check_attributes_conformity() == False
            assert self.jsonLogFileWriteEvent.to_dict() == {}
            assert str(self.jsonLogFileWriteEvent) == "class not conform"

            setattr(self.jsonLogFileWriteEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileWriteEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileWriteEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileWriteEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileWriteEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileWriteEvent.to_dict()
        checksum = self.jsonLogFileWriteEvent.checksum

        assert self.jsonLogFileWriteEvent.update("not_a_dict") == False
        assert self.jsonLogFileWriteEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileWriteEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileWriteEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileWriteEvent.checksum == checksum

        with mock.patch.object(JsonFileWriteEvent, "to_dict", return_value=False):
            assert self.jsonLogFileWriteEvent.to_dict() == {}
        with mock.patch.object(JsonFileWriteEvent, "from_dict", return_value=False):
            assert self.jsonLogFileWriteEvent.from_dict(data) == False
        with mock.patch.object(JsonFileWriteEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileWriteEvent.check_attributes_conformity() == False

        self.jsonLogFileWriteEvent.lock()
        assert self.jsonLogFileWriteEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileWriteEvent.from_dict(data) == False