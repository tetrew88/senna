"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerializationEvent import *

class Test_jsonLogFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileSerializationEvent

            attribute:
                jsonLogFileSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileSerializationEvent = JsonLogFileSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="jsonLogFileSerializationEvent",
            event="json log file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileSerializationEvent, JsonLogFileSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, ClassEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, Event)
        assert isinstance(self.jsonLogFileSerializationEvent, MainClass)
        assert isinstance(self.jsonLogFileSerializationEvent, Exception)

        assert self.jsonLogFileSerializationEvent.id == 1
        assert self.jsonLogFileSerializationEvent.serializationFormat == "json"
        assert self.jsonLogFileSerializationEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileSerializationEvent.targetFileName == "report.log"
        assert self.jsonLogFileSerializationEvent.targetFileSize == 100
        assert self.jsonLogFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileSerializationEvent.targetId == 42
        assert self.jsonLogFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileSerializationEvent.eventType == "jsonLogFileSerializationEvent"
        assert self.jsonLogFileSerializationEvent.classType == "JsonLogFileSerializationEvent"
        assert self.jsonLogFileSerializationEvent.className == "JsonLogFileSerializationEvent"
        assert self.jsonLogFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileSerializationEvent"
        assert defaultEvent.event == "json log file serialization event"
        assert defaultEvent.classType == "JsonLogFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileSerializationEvent.to_dict()
        createdEvent = JsonLogFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileSerializationEvent.to_json()
        createdEvent = JsonLogFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonLogFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileSerializationEvent.to_bytes()
        createdEvent = JsonLogFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonLogFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.jsonLogFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.jsonLogFileSerializationEvent.serializationFormat = "bytes"
        assert self.jsonLogFileSerializationEvent.serializationFormat == "bytes"

        self.jsonLogFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileSerializationEvent.serializationFormat = "dict"
        self.jsonLogFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.jsonLogFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.jsonLogFileSerializationEvent, "_serializationFormat", new=123):
            assert self.jsonLogFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileSerializationEvent.update(updateData) == True
        assert self.jsonLogFileSerializationEvent.id == 99
        assert self.jsonLogFileSerializationEvent.serializationFormat == "bytes"
        assert self.jsonLogFileSerializationEvent.targetId == 88

        assert self.jsonLogFileSerializationEvent.update(False) == False
        assert self.jsonLogFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileSerializationEvent._readOnly = True
        assert self.jsonLogFileSerializationEvent.update(updateData) == False
        self.jsonLogFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.jsonLogFileSerializationEvent.from_dict(data) == True
        assert self.jsonLogFileSerializationEvent.serializationFormat == "dict"
        assert self.jsonLogFileSerializationEvent.targetId == 77

        assert self.jsonLogFileSerializationEvent.from_dict(False) == False
        assert self.jsonLogFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileSerializationEvent._readOnly = True
        assert self.jsonLogFileSerializationEvent.from_dict(data) == False
        self.jsonLogFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileSerializationEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileSerializationEvent.set_target_from_file, self.jsonLogFileSerializationEvent.set_target_from_instance):
            self.jsonLogFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationEvent.targetId == 55
            assert self.jsonLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileSerializationEvent.targetClassId == 12
            assert self.jsonLogFileSerializationEvent.targetClassCode == 0x120
            assert self.jsonLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileSerializationEvent.targetId == 55
            assert self.jsonLogFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileSerializationEvent.lock()
        assert self.jsonLogFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileSerializationEvent.update({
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
        assert self.jsonLogFileSerializationEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileSerializationEvent.targetFileName == "updated.log"
        assert self.jsonLogFileSerializationEvent.targetFileSize == 88
        assert self.jsonLogFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileSerializationEvent.targetId == 43
        assert self.jsonLogFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileSerializationEvent, attrName, new=badValue):
                assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False
                assert self.jsonLogFileSerializationEvent.to_dict() == {}
                assert str(self.jsonLogFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileSerializationEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="json log file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of json log file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file serialization event_identity",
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
                JsonLogFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileSerializationEvent.__init_from_json__(instance.to_json()),
                JsonLogFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileSerializationEvent, FileEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, JsonFileSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, LogFileSerializationEvent)
        assert isinstance(self.jsonLogFileSerializationEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileSerializationEvent.set_target_from_file, self.jsonLogFileSerializationEvent.set_target_from_instance):
            self.jsonLogFileSerializationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationEvent.targetJsonIsValid == True
            assert self.jsonLogFileSerializationEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileSerializationEvent.targetJsonLength == 2

            checksum = self.jsonLogFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSerializationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileSerializationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileSerializationEvent, attrName, newValue)
            assert getattr(self.jsonLogFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSerializationEvent, attrName, badValue)

            assert getattr(self.jsonLogFileSerializationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSerializationEvent, attrName)
            assert getattr(self.jsonLogFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileSerializationEvent.to_dict() == {}
            assert str(self.jsonLogFileSerializationEvent) == "class not conform"

            setattr(self.jsonLogFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileSerializationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileSerializationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSerializationEvent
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

        for setTarget in (self.jsonLogFileSerializationEvent.set_target_from_file, self.jsonLogFileSerializationEvent.set_target_from_instance):
            self.jsonLogFileSerializationEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSerializationEvent.targetLogIsValid == True
            assert self.jsonLogFileSerializationEvent.targetLogEntryCount == 2
            assert self.jsonLogFileSerializationEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileSerializationEvent.targetLogIsValid == False
            assert self.jsonLogFileSerializationEvent.targetLogEntryCount == 2
            assert self.jsonLogFileSerializationEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSerializationEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileSerializationEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSerializationEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileSerializationEvent, attrName, newValue)
            assert getattr(self.jsonLogFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSerializationEvent, attrName, badValue)

            assert getattr(self.jsonLogFileSerializationEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSerializationEvent, attrName)
            assert getattr(self.jsonLogFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileSerializationEvent.to_dict() == {}
            assert str(self.jsonLogFileSerializationEvent) == "class not conform"

            setattr(self.jsonLogFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileSerializationEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileSerializationEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSerializationEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileSerializationEvent.to_dict()
        checksum = self.jsonLogFileSerializationEvent.checksum

        assert self.jsonLogFileSerializationEvent.update("not_a_dict") == False
        assert self.jsonLogFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileSerializationEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSerializationEvent.checksum == checksum

        with mock.patch.object(JsonFileSerializationEvent, "to_dict", return_value=False):
            assert self.jsonLogFileSerializationEvent.to_dict() == {}
        with mock.patch.object(JsonFileSerializationEvent, "from_dict", return_value=False):
            assert self.jsonLogFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(JsonFileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileSerializationEvent.check_attributes_conformity() == False

        self.jsonLogFileSerializationEvent.lock()
        assert self.jsonLogFileSerializationEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSerializationEvent.from_dict(data) == False