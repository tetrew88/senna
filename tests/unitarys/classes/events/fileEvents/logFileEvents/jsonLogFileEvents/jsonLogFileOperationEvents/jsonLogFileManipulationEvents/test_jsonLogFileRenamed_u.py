"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRenamed import *

class Test_jsonLogFileRenamed_u(unittest.TestCase):
    """
        testing class of the JsonLogFileRenamed

            attribute:
                jsonLogFileRenamed: class to test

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
        self.jsonLogFileRenamed = JsonLogFileRenamed(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="rename",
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
            event="json log file renamed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileRenamed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileRenamed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRenamedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileRenamed, JsonLogFileRenamed)
        assert isinstance(self.jsonLogFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonLogFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRenamed, ClassEvent)
        assert isinstance(self.jsonLogFileRenamed, Event)
        assert isinstance(self.jsonLogFileRenamed, MainClass)
        assert isinstance(self.jsonLogFileRenamed, Exception)

        assert self.jsonLogFileRenamed.id == 1
        assert self.jsonLogFileRenamed.targetFilePath == "data/report.log"
        assert self.jsonLogFileRenamed.fileAction == "rename"
        assert self.jsonLogFileRenamed.destinationPath == "data/archive/report.log"
        assert self.jsonLogFileRenamed.targetFileSize == 100
        assert self.jsonLogFileRenamed.targetFileName == "report.log"
        assert self.jsonLogFileRenamed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileRenamed.targetId == 42
        assert self.jsonLogFileRenamed.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileRenamed.eventType == "jsonLogFileManipulationEvent"
        assert self.jsonLogFileRenamed.event == "json log file renamed"
        assert self.jsonLogFileRenamed.classType == "JsonLogFileRenamed"
        assert self.jsonLogFileRenamed.className == "JsonLogFileRenamed"
        assert self.jsonLogFileRenamed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileRenamed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rename"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileManipulationEvent"
        assert defaultEvt.event == "json log file renamed"
        assert defaultEvt.classType == "JsonLogFileRenamed"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileRenamed):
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
            JsonLogFileRenamed(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileRenamed.to_dict()
        createdEvent = JsonLogFileRenamed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRenamed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRenamed.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileRenamed.to_json()
        createdEvent = JsonLogFileRenamed.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRenamed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRenamed.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileRenamed.to_bytes()
        createdEvent = JsonLogFileRenamed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRenamed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRenamed.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileRenamed.set_target_from_file, self.jsonLogFileRenamed.set_target_from_instance):
            self.jsonLogFileRenamed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRenamed.targetId == 55
            assert self.jsonLogFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRenamed.targetClassName == "CustomFile"
            assert self.jsonLogFileRenamed.targetClassId == 12
            assert self.jsonLogFileRenamed.targetClassCode == 0x120
            assert self.jsonLogFileRenamed.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRenamed.targetFileName == sourceFile.fileName
            assert self.jsonLogFileRenamed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileRenamed.lock()
        assert self.jsonLogFileRenamed.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileRenamed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileRenamed.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileRenamed.update({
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
        assert self.jsonLogFileRenamed.targetFileSize == 88
        assert self.jsonLogFileRenamed.targetFilePath == "data/updated.log"
        assert self.jsonLogFileRenamed.targetFileName == "updated.log"
        assert self.jsonLogFileRenamed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileRenamed.targetId == 43
        assert self.jsonLogFileRenamed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileRenamed(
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
            event="json log file renamed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRenamed_identity",
            description="instance of json log file renamed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRenamed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file renamed event_identity",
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
                JsonLogFileRenamed.__init_from_dict__(instance.to_dict()),
                JsonLogFileRenamed.__init_from_json__(instance.to_json()),
                JsonLogFileRenamed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileRenamed, FileEvent)
        assert isinstance(self.jsonLogFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonLogFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonLogFileRenamed, FileRenamed)
        assert isinstance(self.jsonLogFileRenamed, JsonFileEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonFileManipulationEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonFileRenamed)
        assert isinstance(self.jsonLogFileRenamed, LogFileEvent)
        assert isinstance(self.jsonLogFileRenamed, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileRenamed, LogFileManipulationEvent)
        assert isinstance(self.jsonLogFileRenamed, LogFileRenamed)
        assert isinstance(self.jsonLogFileRenamed, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileRenamed, JsonLogFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileRenamed.set_target_from_file, self.jsonLogFileRenamed.set_target_from_instance):
            self.jsonLogFileRenamed.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRenamed.targetJsonIsValid == True
            assert self.jsonLogFileRenamed.targetJsonRootType == "lines"
            assert self.jsonLogFileRenamed.targetJsonLength == 2

            checksum = self.jsonLogFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRenamed.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileRenamed()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileRenamed, attrName, newValue)
            assert getattr(self.jsonLogFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRenamed, attrName, badValue)

            assert getattr(self.jsonLogFileRenamed, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRenamed, attrName)
            assert getattr(self.jsonLogFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRenamed.check_attributes_conformity() == False
            assert self.jsonLogFileRenamed.to_dict() == {}
            assert str(self.jsonLogFileRenamed) == "class not conform"

            setattr(self.jsonLogFileRenamed, f"_{attrName}", goodValue)
            assert self.jsonLogFileRenamed.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileRenamed.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileRenamed.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRenamed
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

        for setTarget in (self.jsonLogFileRenamed.set_target_from_file, self.jsonLogFileRenamed.set_target_from_instance):
            self.jsonLogFileRenamed.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRenamed.targetLogIsValid == True
            assert self.jsonLogFileRenamed.targetLogEntryCount == 2
            assert self.jsonLogFileRenamed.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileRenamed.targetLogIsValid == False
            assert self.jsonLogFileRenamed.targetLogEntryCount == 2
            assert self.jsonLogFileRenamed.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRenamed.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileRenamed()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileRenamed(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileRenamed, attrName, newValue)
            assert getattr(self.jsonLogFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRenamed, attrName, badValue)

            assert getattr(self.jsonLogFileRenamed, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRenamed, attrName)
            assert getattr(self.jsonLogFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRenamed.check_attributes_conformity() == False
            assert self.jsonLogFileRenamed.to_dict() == {}
            assert str(self.jsonLogFileRenamed) == "class not conform"

            setattr(self.jsonLogFileRenamed, f"_{attrName}", goodValue)
            assert self.jsonLogFileRenamed.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileRenamed.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileRenamed.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRenamed
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileRenamed.to_dict()
        checksum = self.jsonLogFileRenamed.checksum

        assert self.jsonLogFileRenamed.update("not_a_dict") == False
        assert self.jsonLogFileRenamed.update({"unknownKey": 1}) == False
        assert self.jsonLogFileRenamed.from_dict("not_a_dict") == False
        assert self.jsonLogFileRenamed.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRenamed.checksum == checksum

        with mock.patch.object(JsonFileRenamed, "to_dict", return_value=False):
            assert self.jsonLogFileRenamed.to_dict() == {}
        with mock.patch.object(JsonFileRenamed, "from_dict", return_value=False):
            assert self.jsonLogFileRenamed.from_dict(data) == False
        with mock.patch.object(JsonFileRenamed, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileRenamed.check_attributes_conformity() == False

        self.jsonLogFileRenamed.lock()
        assert self.jsonLogFileRenamed.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRenamed.from_dict(data) == False