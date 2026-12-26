"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRotated import *

class Test_jsonLogFileRotated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileRotated

            attribute:
                jsonLogFileRotated: class to test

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
        self.jsonLogFileRotated = JsonLogFileRotated(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="rotate",
            destinationPath="data/archive/report.log",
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
            event="json log file rotated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileRotated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileRotated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["logFileRotatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileRotated, JsonLogFileRotated)
        assert isinstance(self.jsonLogFileRotated, FileManipulationEvent)
        assert isinstance(self.jsonLogFileRotated, FileOperationEvent)
        assert isinstance(self.jsonLogFileRotated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRotated, ClassEvent)
        assert isinstance(self.jsonLogFileRotated, Event)
        assert isinstance(self.jsonLogFileRotated, MainClass)
        assert isinstance(self.jsonLogFileRotated, Exception)

        assert self.jsonLogFileRotated.id == 1
        assert self.jsonLogFileRotated.targetFilePath == "data/report.log"
        assert self.jsonLogFileRotated.fileAction == "rotate"
        assert self.jsonLogFileRotated.destinationPath == "data/archive/report.log"
        assert self.jsonLogFileRotated.targetFileSize == 100
        assert self.jsonLogFileRotated.targetFileName == "report.log"
        assert self.jsonLogFileRotated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileRotated.targetId == 42
        assert self.jsonLogFileRotated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileRotated.eventType == "jsonLogFileManipulationEvent"
        assert self.jsonLogFileRotated.event == "json log file rotated"
        assert self.jsonLogFileRotated.classType == "JsonLogFileRotated"
        assert self.jsonLogFileRotated.className == "JsonLogFileRotated"
        assert self.jsonLogFileRotated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileRotated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rotate"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileManipulationEvent"
        assert defaultEvt.event == "json log file rotated"
        assert defaultEvt.classType == "JsonLogFileRotated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileRotated):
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
            JsonLogFileRotated(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileRotated(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileRotated(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileRotated.to_dict()
        createdEvent = JsonLogFileRotated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRotated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRotated.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileRotated.to_json()
        createdEvent = JsonLogFileRotated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRotated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRotated.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileRotated.to_bytes()
        createdEvent = JsonLogFileRotated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileRotated)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rotate"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRotated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRotated.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileRotated.set_target_from_file, self.jsonLogFileRotated.set_target_from_instance):
            self.jsonLogFileRotated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRotated.targetId == 55
            assert self.jsonLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRotated.targetClassName == "CustomFile"
            assert self.jsonLogFileRotated.targetClassId == 12
            assert self.jsonLogFileRotated.targetClassCode == 0x120
            assert self.jsonLogFileRotated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRotated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileRotated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileRotated.lock()
        assert self.jsonLogFileRotated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileRotated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileRotated.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileRotated.update({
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
        assert self.jsonLogFileRotated.targetFileSize == 88
        assert self.jsonLogFileRotated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileRotated.targetFileName == "updated.log"
        assert self.jsonLogFileRotated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileRotated.targetId == 43
        assert self.jsonLogFileRotated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileRotated(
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
            event="json log file rotated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="LogFileRotated_identity",
            description="instance of json log file rotated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="LogFileRotated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file rotated event_identity",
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
                JsonLogFileRotated.__init_from_dict__(instance.to_dict()),
                JsonLogFileRotated.__init_from_json__(instance.to_json()),
                JsonLogFileRotated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileRotated, FileEvent)
        assert isinstance(self.jsonLogFileRotated, FileOperationEvent)
        assert isinstance(self.jsonLogFileRotated, FileManipulationEvent)
        assert isinstance(self.jsonLogFileRotated, JsonFileEvent)
        assert isinstance(self.jsonLogFileRotated, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileRotated, JsonFileManipulationEvent)
        assert isinstance(self.jsonLogFileRotated, LogFileEvent)
        assert isinstance(self.jsonLogFileRotated, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileRotated, LogFileManipulationEvent)
        assert isinstance(self.jsonLogFileRotated, LogFileRotated)
        assert isinstance(self.jsonLogFileRotated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRotated, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileRotated, JsonLogFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileRotated.set_target_from_file, self.jsonLogFileRotated.set_target_from_instance):
            self.jsonLogFileRotated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRotated.targetJsonIsValid == True
            assert self.jsonLogFileRotated.targetJsonRootType == "lines"
            assert self.jsonLogFileRotated.targetJsonLength == 2

            checksum = self.jsonLogFileRotated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRotated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileRotated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileRotated, attrName, newValue)
            assert getattr(self.jsonLogFileRotated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRotated, attrName, badValue)

            assert getattr(self.jsonLogFileRotated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRotated, attrName)
            assert getattr(self.jsonLogFileRotated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRotated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRotated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRotated.check_attributes_conformity() == False
            assert self.jsonLogFileRotated.to_dict() == {}
            assert str(self.jsonLogFileRotated) == "class not conform"

            setattr(self.jsonLogFileRotated, f"_{attrName}", goodValue)
            assert self.jsonLogFileRotated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileRotated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileRotated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRotated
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

        for setTarget in (self.jsonLogFileRotated.set_target_from_file, self.jsonLogFileRotated.set_target_from_instance):
            self.jsonLogFileRotated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRotated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRotated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRotated.targetLogIsValid == True
            assert self.jsonLogFileRotated.targetLogEntryCount == 2
            assert self.jsonLogFileRotated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileRotated.targetLogIsValid == False
            assert self.jsonLogFileRotated.targetLogEntryCount == 2
            assert self.jsonLogFileRotated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileRotated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRotated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileRotated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileRotated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileRotated, attrName, newValue)
            assert getattr(self.jsonLogFileRotated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRotated, attrName, badValue)

            assert getattr(self.jsonLogFileRotated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRotated, attrName)
            assert getattr(self.jsonLogFileRotated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRotated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRotated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRotated.check_attributes_conformity() == False
            assert self.jsonLogFileRotated.to_dict() == {}
            assert str(self.jsonLogFileRotated) == "class not conform"

            setattr(self.jsonLogFileRotated, f"_{attrName}", goodValue)
            assert self.jsonLogFileRotated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileRotated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileRotated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileRotated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRotated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileRotated.to_dict()
        checksum = self.jsonLogFileRotated.checksum

        assert self.jsonLogFileRotated.update("not_a_dict") == False
        assert self.jsonLogFileRotated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileRotated.from_dict("not_a_dict") == False
        assert self.jsonLogFileRotated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRotated.checksum == checksum

        with mock.patch.object(LogFileRotated, "to_dict", return_value=False):
            assert self.jsonLogFileRotated.to_dict() == {}
        with mock.patch.object(LogFileRotated, "from_dict", return_value=False):
            assert self.jsonLogFileRotated.from_dict(data) == False
        with mock.patch.object(LogFileRotated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileRotated.check_attributes_conformity() == False

        self.jsonLogFileRotated.lock()
        assert self.jsonLogFileRotated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRotated.from_dict(data) == False