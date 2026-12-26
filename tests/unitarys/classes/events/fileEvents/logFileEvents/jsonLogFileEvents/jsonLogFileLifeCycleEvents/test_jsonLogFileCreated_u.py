"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCreated import *

class Test_jsonLogFileCreated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileCreated

            attribute:
                jsonLogFileCreated: class to test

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
        self.jsonLogFileCreated = JsonLogFileCreated(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileCreated",
            event="json log file created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileCreated, JsonLogFileCreated)
        assert isinstance(self.jsonLogFileCreated, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCreated, ClassLifeCycleEvent)
        assert isinstance(self.jsonLogFileCreated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCreated, ClassEvent)
        assert isinstance(self.jsonLogFileCreated, Event)
        assert isinstance(self.jsonLogFileCreated, MainClass)
        assert isinstance(self.jsonLogFileCreated, Exception)

        assert self.jsonLogFileCreated.id == 1
        assert self.jsonLogFileCreated.targetFilePath == "data/report.log"
        assert self.jsonLogFileCreated.targetFileName == "report.log"
        assert self.jsonLogFileCreated.targetFileSize == 100
        assert self.jsonLogFileCreated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileCreated.targetId == 42
        assert self.jsonLogFileCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileCreated.targetClassName == "TestTargetFile"
        assert self.jsonLogFileCreated.targetClassId == 10
        assert self.jsonLogFileCreated.targetClassCode == 0x100
        assert self.jsonLogFileCreated.eventType == "jsonLogFileCreated"
        assert self.jsonLogFileCreated.event == "json log file created"
        assert self.jsonLogFileCreated.classType == "JsonLogFileCreated"
        assert self.jsonLogFileCreated.className == "JsonLogFileCreated"
        assert self.jsonLogFileCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCreated = JsonLogFileCreated(readOnly=False)
        assert defaultFileCreated.id == 0
        assert defaultFileCreated.targetId == 0
        assert defaultFileCreated.targetClassUuid == ""
        assert defaultFileCreated.eventType == "jsonLogFileLifeCycleEvent"
        assert defaultFileCreated.event == "json log file created"
        assert defaultFileCreated.classType == "JsonLogFileCreated"
        assert defaultFileCreated.className == "JsonLogFileCreated"
        assert defaultFileCreated.isConform == True

        with self.assertRaises(JsonLogFileCreated):
            raise defaultFileCreated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassEvent):
            raise defaultFileCreated
        with self.assertRaises(Event):
            raise defaultFileCreated

        with self.assertRaises(TypeError):
            JsonLogFileCreated(id="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileCreated.to_dict()
        createdEvent = JsonLogFileCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonLogFileCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileCreated.to_json()
        createdEvent = JsonLogFileCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileCreated.id
        assert createdEvent.targetId == self.jsonLogFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileCreated.to_bytes()
        createdEvent = JsonLogFileCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileCreated.id
        assert createdEvent.targetId == self.jsonLogFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileCreated.set_target_from_file, self.jsonLogFileCreated.set_target_from_instance):
            self.jsonLogFileCreated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCreated.targetId == 55
            assert self.jsonLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCreated.targetClassName == "CustomFile"
            assert self.jsonLogFileCreated.targetClassId == 12
            assert self.jsonLogFileCreated.targetClassCode == 0x120
            assert self.jsonLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCreated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileCreated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileCreated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileCreated.targetId == 55
            assert self.jsonLogFileCreated.targetFileSize == sourceFile.fileSize

        self.jsonLogFileCreated.lock()
        assert self.jsonLogFileCreated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileCreated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileCreated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileCreated.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.jsonLogFileCreated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileCreated.targetFileName == "updated.log"
        assert self.jsonLogFileCreated.targetFileSize == 88
        assert self.jsonLogFileCreated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileCreated.targetId == 43
        assert self.jsonLogFileCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileCreated(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileLifeCycleEvent_identity",
            event="json log file created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCreated_identity",
            description="instance of json log file created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file created event_identity",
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
                JsonLogFileCreated.__init_from_dict__(instance.to_dict()),
                JsonLogFileCreated.__init_from_json__(instance.to_json()),
                JsonLogFileCreated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileCreated, FileEvent)
        assert isinstance(self.jsonLogFileCreated, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCreated, FileCreated)
        assert isinstance(self.jsonLogFileCreated, JsonFileEvent)
        assert isinstance(self.jsonLogFileCreated, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCreated, JsonFileCreated)
        assert isinstance(self.jsonLogFileCreated, LogFileEvent)
        assert isinstance(self.jsonLogFileCreated, LogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCreated, LogFileCreated)
        assert isinstance(self.jsonLogFileCreated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCreated, JsonLogFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileCreated.set_target_from_file, self.jsonLogFileCreated.set_target_from_instance):
            self.jsonLogFileCreated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCreated.targetJsonIsValid == True
            assert self.jsonLogFileCreated.targetJsonRootType == "lines"
            assert self.jsonLogFileCreated.targetJsonLength == 2

            checksum = self.jsonLogFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCreated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileCreated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileCreated, attrName, newValue)
            assert getattr(self.jsonLogFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCreated, attrName, badValue)

            assert getattr(self.jsonLogFileCreated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCreated, attrName)
            assert getattr(self.jsonLogFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCreated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCreated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCreated.check_attributes_conformity() == False
            assert self.jsonLogFileCreated.to_dict() == {}
            assert str(self.jsonLogFileCreated) == "class not conform"

            setattr(self.jsonLogFileCreated, f"_{attrName}", goodValue)
            assert self.jsonLogFileCreated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileCreated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileCreated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCreated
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

        for setTarget in (self.jsonLogFileCreated.set_target_from_file, self.jsonLogFileCreated.set_target_from_instance):
            self.jsonLogFileCreated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCreated.targetLogIsValid == True
            assert self.jsonLogFileCreated.targetLogEntryCount == 2
            assert self.jsonLogFileCreated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileCreated.targetLogIsValid == False
            assert self.jsonLogFileCreated.targetLogEntryCount == 2
            assert self.jsonLogFileCreated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCreated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileCreated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCreated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileCreated, attrName, newValue)
            assert getattr(self.jsonLogFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCreated, attrName, badValue)

            assert getattr(self.jsonLogFileCreated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCreated, attrName)
            assert getattr(self.jsonLogFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCreated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCreated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCreated.check_attributes_conformity() == False
            assert self.jsonLogFileCreated.to_dict() == {}
            assert str(self.jsonLogFileCreated) == "class not conform"

            setattr(self.jsonLogFileCreated, f"_{attrName}", goodValue)
            assert self.jsonLogFileCreated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileCreated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileCreated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCreated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileCreated.to_dict()
        checksum = self.jsonLogFileCreated.checksum

        assert self.jsonLogFileCreated.update("not_a_dict") == False
        assert self.jsonLogFileCreated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileCreated.from_dict("not_a_dict") == False
        assert self.jsonLogFileCreated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCreated.checksum == checksum

        with mock.patch.object(JsonFileCreated, "to_dict", return_value=False):
            assert self.jsonLogFileCreated.to_dict() == {}
        with mock.patch.object(JsonFileCreated, "from_dict", return_value=False):
            assert self.jsonLogFileCreated.from_dict(data) == False
        with mock.patch.object(JsonFileCreated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileCreated.check_attributes_conformity() == False

        self.jsonLogFileCreated.lock()
        assert self.jsonLogFileCreated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCreated.from_dict(data) == False