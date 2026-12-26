"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileCopied import *

class Test_jsonLogFileCopied_u(unittest.TestCase):
    """
        testing class of the JsonLogFileCopied

            attribute:
                jsonLogFileCopied: class to test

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
        self.jsonLogFileCopied = JsonLogFileCopied(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="copy",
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
            event="json log file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileCopied, JsonLogFileCopied)
        assert isinstance(self.jsonLogFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonLogFileCopied, FileOperationEvent)
        assert isinstance(self.jsonLogFileCopied, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCopied, ClassEvent)
        assert isinstance(self.jsonLogFileCopied, Event)
        assert isinstance(self.jsonLogFileCopied, MainClass)
        assert isinstance(self.jsonLogFileCopied, Exception)

        assert self.jsonLogFileCopied.id == 1
        assert self.jsonLogFileCopied.targetFilePath == "data/report.log"
        assert self.jsonLogFileCopied.fileAction == "copy"
        assert self.jsonLogFileCopied.destinationPath == "data/archive/report.log"
        assert self.jsonLogFileCopied.targetFileSize == 100
        assert self.jsonLogFileCopied.targetFileName == "report.log"
        assert self.jsonLogFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileCopied.targetId == 42
        assert self.jsonLogFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileCopied.eventType == "jsonLogFileManipulationEvent"
        assert self.jsonLogFileCopied.event == "json log file copied"
        assert self.jsonLogFileCopied.classType == "JsonLogFileCopied"
        assert self.jsonLogFileCopied.className == "JsonLogFileCopied"
        assert self.jsonLogFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileManipulationEvent"
        assert defaultEvt.event == "json log file copied"
        assert defaultEvt.classType == "JsonLogFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileCopied):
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
            JsonLogFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileCopied.to_dict()
        createdEvent = JsonLogFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCopied.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileCopied.to_json()
        createdEvent = JsonLogFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileCopied.to_bytes()
        createdEvent = JsonLogFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.log"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileCopied.set_target_from_file, self.jsonLogFileCopied.set_target_from_instance):
            self.jsonLogFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCopied.targetId == 55
            assert self.jsonLogFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCopied.targetClassName == "CustomFile"
            assert self.jsonLogFileCopied.targetClassId == 12
            assert self.jsonLogFileCopied.targetClassCode == 0x120
            assert self.jsonLogFileCopied.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCopied.targetFileName == sourceFile.fileName
            assert self.jsonLogFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileCopied.lock()
        assert self.jsonLogFileCopied.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileCopied.update({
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
        assert self.jsonLogFileCopied.targetFileSize == 88
        assert self.jsonLogFileCopied.targetFilePath == "data/updated.log"
        assert self.jsonLogFileCopied.targetFileName == "updated.log"
        assert self.jsonLogFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileCopied.targetId == 43
        assert self.jsonLogFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileCopied(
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
            event="json log file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of json log file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file copied event_identity",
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
                JsonLogFileCopied.__init_from_dict__(instance.to_dict()),
                JsonLogFileCopied.__init_from_json__(instance.to_json()),
                JsonLogFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileCopied, FileEvent)
        assert isinstance(self.jsonLogFileCopied, FileOperationEvent)
        assert isinstance(self.jsonLogFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonLogFileCopied, FileCopied)
        assert isinstance(self.jsonLogFileCopied, JsonFileEvent)
        assert isinstance(self.jsonLogFileCopied, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileCopied, JsonFileManipulationEvent)
        assert isinstance(self.jsonLogFileCopied, JsonFileCopied)
        assert isinstance(self.jsonLogFileCopied, LogFileEvent)
        assert isinstance(self.jsonLogFileCopied, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileCopied, LogFileManipulationEvent)
        assert isinstance(self.jsonLogFileCopied, LogFileCopied)
        assert isinstance(self.jsonLogFileCopied, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCopied, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileCopied, JsonLogFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileCopied.set_target_from_file, self.jsonLogFileCopied.set_target_from_instance):
            self.jsonLogFileCopied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCopied.targetJsonIsValid == True
            assert self.jsonLogFileCopied.targetJsonRootType == "lines"
            assert self.jsonLogFileCopied.targetJsonLength == 2

            checksum = self.jsonLogFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCopied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileCopied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileCopied, attrName, newValue)
            assert getattr(self.jsonLogFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCopied, attrName, badValue)

            assert getattr(self.jsonLogFileCopied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCopied, attrName)
            assert getattr(self.jsonLogFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCopied, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCopied, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCopied.check_attributes_conformity() == False
            assert self.jsonLogFileCopied.to_dict() == {}
            assert str(self.jsonLogFileCopied) == "class not conform"

            setattr(self.jsonLogFileCopied, f"_{attrName}", goodValue)
            assert self.jsonLogFileCopied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileCopied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileCopied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCopied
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

        for setTarget in (self.jsonLogFileCopied.set_target_from_file, self.jsonLogFileCopied.set_target_from_instance):
            self.jsonLogFileCopied.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCopied.targetLogIsValid == True
            assert self.jsonLogFileCopied.targetLogEntryCount == 2
            assert self.jsonLogFileCopied.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileCopied.targetLogIsValid == False
            assert self.jsonLogFileCopied.targetLogEntryCount == 2
            assert self.jsonLogFileCopied.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCopied.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileCopied()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCopied(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileCopied, attrName, newValue)
            assert getattr(self.jsonLogFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCopied, attrName, badValue)

            assert getattr(self.jsonLogFileCopied, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCopied, attrName)
            assert getattr(self.jsonLogFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCopied, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCopied, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCopied.check_attributes_conformity() == False
            assert self.jsonLogFileCopied.to_dict() == {}
            assert str(self.jsonLogFileCopied) == "class not conform"

            setattr(self.jsonLogFileCopied, f"_{attrName}", goodValue)
            assert self.jsonLogFileCopied.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileCopied.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileCopied.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCopied
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileCopied.to_dict()
        checksum = self.jsonLogFileCopied.checksum

        assert self.jsonLogFileCopied.update("not_a_dict") == False
        assert self.jsonLogFileCopied.update({"unknownKey": 1}) == False
        assert self.jsonLogFileCopied.from_dict("not_a_dict") == False
        assert self.jsonLogFileCopied.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCopied.checksum == checksum

        with mock.patch.object(JsonFileCopied, "to_dict", return_value=False):
            assert self.jsonLogFileCopied.to_dict() == {}
        with mock.patch.object(JsonFileCopied, "from_dict", return_value=False):
            assert self.jsonLogFileCopied.from_dict(data) == False
        with mock.patch.object(JsonFileCopied, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileCopied.check_attributes_conformity() == False

        self.jsonLogFileCopied.lock()
        assert self.jsonLogFileCopied.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCopied.from_dict(data) == False