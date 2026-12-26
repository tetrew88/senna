"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileAppended import *

class Test_jsonLogFileAppended_u(unittest.TestCase):
    """
        testing class of the JsonLogFileAppended

            attribute:
                jsonLogFileAppended: class to test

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
        self.jsonLogFileAppended = JsonLogFileAppended(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="append",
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
            event="json log file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileAppended, JsonLogFileAppended)
        assert isinstance(self.jsonLogFileAppended, FileWriteEvent)
        assert isinstance(self.jsonLogFileAppended, FileOperationEvent)
        assert isinstance(self.jsonLogFileAppended, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAppended, ClassEvent)
        assert isinstance(self.jsonLogFileAppended, Event)
        assert isinstance(self.jsonLogFileAppended, MainClass)
        assert isinstance(self.jsonLogFileAppended, Exception)

        assert self.jsonLogFileAppended.id == 1
        assert self.jsonLogFileAppended.targetFilePath == "data/report.log"
        assert self.jsonLogFileAppended.fileAction == "append"
        assert self.jsonLogFileAppended.targetFileSize == 100
        assert self.jsonLogFileAppended.targetFileName == "report.log"
        assert self.jsonLogFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileAppended.targetId == 42
        assert self.jsonLogFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileAppended.eventType == "jsonLogFileWriteEvent"
        assert self.jsonLogFileAppended.event == "json log file appended"
        assert self.jsonLogFileAppended.classType == "JsonLogFileAppended"
        assert self.jsonLogFileAppended.className == "JsonLogFileAppended"
        assert self.jsonLogFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileWriteEvent"
        assert defaultEvt.event == "json log file appended"
        assert defaultEvt.classType == "JsonLogFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileAppended):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            JsonLogFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileAppended.to_dict()
        createdEvent = JsonLogFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAppended.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileAppended.to_json()
        createdEvent = JsonLogFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileAppended.to_bytes()
        createdEvent = JsonLogFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileAppended.set_target_from_file, self.jsonLogFileAppended.set_target_from_instance):
            self.jsonLogFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAppended.targetId == 55
            assert self.jsonLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAppended.targetClassName == "CustomFile"
            assert self.jsonLogFileAppended.targetClassId == 12
            assert self.jsonLogFileAppended.targetClassCode == 0x120
            assert self.jsonLogFileAppended.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAppended.targetFileName == sourceFile.fileName
            assert self.jsonLogFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileAppended.lock()
        assert self.jsonLogFileAppended.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileAppended.update({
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
        assert self.jsonLogFileAppended.targetFileSize == 88
        assert self.jsonLogFileAppended.targetFilePath == "data/updated.log"
        assert self.jsonLogFileAppended.targetFileName == "updated.log"
        assert self.jsonLogFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileAppended.targetId == 43
        assert self.jsonLogFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileAppended(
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
            event="json log file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of json log file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file appended event_identity",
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
                JsonLogFileAppended.__init_from_dict__(instance.to_dict()),
                JsonLogFileAppended.__init_from_json__(instance.to_json()),
                JsonLogFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileAppended, FileEvent)
        assert isinstance(self.jsonLogFileAppended, FileOperationEvent)
        assert isinstance(self.jsonLogFileAppended, FileWriteEvent)
        assert isinstance(self.jsonLogFileAppended, FileAppended)
        assert isinstance(self.jsonLogFileAppended, JsonFileEvent)
        assert isinstance(self.jsonLogFileAppended, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileAppended, JsonFileWriteEvent)
        assert isinstance(self.jsonLogFileAppended, JsonFileAppended)
        assert isinstance(self.jsonLogFileAppended, LogFileEvent)
        assert isinstance(self.jsonLogFileAppended, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileAppended, LogFileWriteEvent)
        assert isinstance(self.jsonLogFileAppended, LogFileAppended)
        assert isinstance(self.jsonLogFileAppended, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAppended, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileAppended, JsonLogFileWriteEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileAppended.set_target_from_file, self.jsonLogFileAppended.set_target_from_instance):
            self.jsonLogFileAppended.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAppended.targetJsonIsValid == True
            assert self.jsonLogFileAppended.targetJsonRootType == "lines"
            assert self.jsonLogFileAppended.targetJsonLength == 2

            checksum = self.jsonLogFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAppended.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileAppended()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileAppended, attrName, newValue)
            assert getattr(self.jsonLogFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAppended, attrName, badValue)

            assert getattr(self.jsonLogFileAppended, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAppended, attrName)
            assert getattr(self.jsonLogFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAppended, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAppended, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAppended.check_attributes_conformity() == False
            assert self.jsonLogFileAppended.to_dict() == {}
            assert str(self.jsonLogFileAppended) == "class not conform"

            setattr(self.jsonLogFileAppended, f"_{attrName}", goodValue)
            assert self.jsonLogFileAppended.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileAppended.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileAppended.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAppended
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

        for setTarget in (self.jsonLogFileAppended.set_target_from_file, self.jsonLogFileAppended.set_target_from_instance):
            self.jsonLogFileAppended.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAppended.targetLogIsValid == True
            assert self.jsonLogFileAppended.targetLogEntryCount == 2
            assert self.jsonLogFileAppended.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileAppended.targetLogIsValid == False
            assert self.jsonLogFileAppended.targetLogEntryCount == 2
            assert self.jsonLogFileAppended.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAppended.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileAppended()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAppended(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileAppended, attrName, newValue)
            assert getattr(self.jsonLogFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAppended, attrName, badValue)

            assert getattr(self.jsonLogFileAppended, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAppended, attrName)
            assert getattr(self.jsonLogFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAppended, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAppended, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAppended.check_attributes_conformity() == False
            assert self.jsonLogFileAppended.to_dict() == {}
            assert str(self.jsonLogFileAppended) == "class not conform"

            setattr(self.jsonLogFileAppended, f"_{attrName}", goodValue)
            assert self.jsonLogFileAppended.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileAppended.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileAppended.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAppended
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileAppended.to_dict()
        checksum = self.jsonLogFileAppended.checksum

        assert self.jsonLogFileAppended.update("not_a_dict") == False
        assert self.jsonLogFileAppended.update({"unknownKey": 1}) == False
        assert self.jsonLogFileAppended.from_dict("not_a_dict") == False
        assert self.jsonLogFileAppended.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAppended.checksum == checksum

        with mock.patch.object(JsonFileAppended, "to_dict", return_value=False):
            assert self.jsonLogFileAppended.to_dict() == {}
        with mock.patch.object(JsonFileAppended, "from_dict", return_value=False):
            assert self.jsonLogFileAppended.from_dict(data) == False
        with mock.patch.object(JsonFileAppended, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileAppended.check_attributes_conformity() == False

        self.jsonLogFileAppended.lock()
        assert self.jsonLogFileAppended.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAppended.from_dict(data) == False