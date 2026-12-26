"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileDeleted import *

class Test_jsonLogFileDeleted_u(unittest.TestCase):
    """
        testing class of the JsonLogFileDeleted

            attribute:
                jsonLogFileDeleted: class to test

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
        self.jsonLogFileDeleted = JsonLogFileDeleted(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileManipulationEvent",
            event="json log file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileDeleted, JsonLogFileDeleted)
        assert isinstance(self.jsonLogFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonLogFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDeleted, ClassEvent)
        assert isinstance(self.jsonLogFileDeleted, Event)
        assert isinstance(self.jsonLogFileDeleted, MainClass)
        assert isinstance(self.jsonLogFileDeleted, Exception)

        assert self.jsonLogFileDeleted.id == 1
        assert self.jsonLogFileDeleted.targetFilePath == "data/report.log"
        assert self.jsonLogFileDeleted.fileAction == "delete"
        assert self.jsonLogFileDeleted.destinationPath == ""
        assert self.jsonLogFileDeleted.targetFileSize == 100
        assert self.jsonLogFileDeleted.targetFileName == "report.log"
        assert self.jsonLogFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileDeleted.targetId == 42
        assert self.jsonLogFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileDeleted.eventType == "jsonLogFileManipulationEvent"
        assert self.jsonLogFileDeleted.event == "json log file deleted"
        assert self.jsonLogFileDeleted.classType == "JsonLogFileDeleted"
        assert self.jsonLogFileDeleted.className == "JsonLogFileDeleted"
        assert self.jsonLogFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileManipulationEvent"
        assert defaultEvt.event == "json log file deleted"
        assert defaultEvt.classType == "JsonLogFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileDeleted):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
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
            JsonLogFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileDeleted.to_dict()
        createdEvent = JsonLogFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDeleted.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileDeleted.to_json()
        createdEvent = JsonLogFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileDeleted.to_bytes()
        createdEvent = JsonLogFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileDeleted.set_target_from_file, self.jsonLogFileDeleted.set_target_from_instance):
            self.jsonLogFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDeleted.targetId == 55
            assert self.jsonLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDeleted.targetClassName == "CustomFile"
            assert self.jsonLogFileDeleted.targetClassId == 12
            assert self.jsonLogFileDeleted.targetClassCode == 0x120
            assert self.jsonLogFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDeleted.targetFileName == sourceFile.fileName
            assert self.jsonLogFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileDeleted.lock()
        assert self.jsonLogFileDeleted.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileDeleted.update({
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
        assert self.jsonLogFileDeleted.targetFileSize == 88
        assert self.jsonLogFileDeleted.targetFilePath == "data/updated.log"
        assert self.jsonLogFileDeleted.targetFileName == "updated.log"
        assert self.jsonLogFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileDeleted.targetId == 43
        assert self.jsonLogFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileDeleted(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="json log file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of json log file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file deleted event_identity",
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
                JsonLogFileDeleted.__init_from_dict__(instance.to_dict()),
                JsonLogFileDeleted.__init_from_json__(instance.to_json()),
                JsonLogFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileDeleted, FileEvent)
        assert isinstance(self.jsonLogFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonLogFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonLogFileDeleted, FileDeleted)
        assert isinstance(self.jsonLogFileDeleted, JsonFileEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonFileManipulationEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonFileDeleted)
        assert isinstance(self.jsonLogFileDeleted, LogFileEvent)
        assert isinstance(self.jsonLogFileDeleted, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileDeleted, LogFileManipulationEvent)
        assert isinstance(self.jsonLogFileDeleted, LogFileDeleted)
        assert isinstance(self.jsonLogFileDeleted, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileDeleted, JsonLogFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileDeleted.set_target_from_file, self.jsonLogFileDeleted.set_target_from_instance):
            self.jsonLogFileDeleted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDeleted.targetJsonIsValid == True
            assert self.jsonLogFileDeleted.targetJsonRootType == "lines"
            assert self.jsonLogFileDeleted.targetJsonLength == 2

            checksum = self.jsonLogFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDeleted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileDeleted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileDeleted, attrName, newValue)
            assert getattr(self.jsonLogFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDeleted, attrName, badValue)

            assert getattr(self.jsonLogFileDeleted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDeleted, attrName)
            assert getattr(self.jsonLogFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDeleted.check_attributes_conformity() == False
            assert self.jsonLogFileDeleted.to_dict() == {}
            assert str(self.jsonLogFileDeleted) == "class not conform"

            setattr(self.jsonLogFileDeleted, f"_{attrName}", goodValue)
            assert self.jsonLogFileDeleted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileDeleted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileDeleted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDeleted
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

        for setTarget in (self.jsonLogFileDeleted.set_target_from_file, self.jsonLogFileDeleted.set_target_from_instance):
            self.jsonLogFileDeleted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDeleted.targetLogIsValid == True
            assert self.jsonLogFileDeleted.targetLogEntryCount == 2
            assert self.jsonLogFileDeleted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileDeleted.targetLogIsValid == False
            assert self.jsonLogFileDeleted.targetLogEntryCount == 2
            assert self.jsonLogFileDeleted.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDeleted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileDeleted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileDeleted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileDeleted, attrName, newValue)
            assert getattr(self.jsonLogFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDeleted, attrName, badValue)

            assert getattr(self.jsonLogFileDeleted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDeleted, attrName)
            assert getattr(self.jsonLogFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDeleted.check_attributes_conformity() == False
            assert self.jsonLogFileDeleted.to_dict() == {}
            assert str(self.jsonLogFileDeleted) == "class not conform"

            setattr(self.jsonLogFileDeleted, f"_{attrName}", goodValue)
            assert self.jsonLogFileDeleted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileDeleted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileDeleted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDeleted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileDeleted.to_dict()
        checksum = self.jsonLogFileDeleted.checksum

        assert self.jsonLogFileDeleted.update("not_a_dict") == False
        assert self.jsonLogFileDeleted.update({"unknownKey": 1}) == False
        assert self.jsonLogFileDeleted.from_dict("not_a_dict") == False
        assert self.jsonLogFileDeleted.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDeleted.checksum == checksum

        with mock.patch.object(JsonFileDeleted, "to_dict", return_value=False):
            assert self.jsonLogFileDeleted.to_dict() == {}
        with mock.patch.object(JsonFileDeleted, "from_dict", return_value=False):
            assert self.jsonLogFileDeleted.from_dict(data) == False
        with mock.patch.object(JsonFileDeleted, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileDeleted.check_attributes_conformity() == False

        self.jsonLogFileDeleted.lock()
        assert self.jsonLogFileDeleted.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDeleted.from_dict(data) == False