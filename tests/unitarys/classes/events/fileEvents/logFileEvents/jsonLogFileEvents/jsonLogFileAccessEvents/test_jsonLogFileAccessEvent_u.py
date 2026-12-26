"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAccessEvent import *

class Test_jsonLogFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileAccessEvent

            attribute:
                jsonLogFileAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.jsonLogFileAccessEvent = JsonLogFileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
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
            eventType="jsonLogFileAccessEvent",
            event="json log file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileAccessEvent, JsonLogFileAccessEvent)
        assert isinstance(self.jsonLogFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.jsonLogFileAccessEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAccessEvent, ClassEvent)
        assert isinstance(self.jsonLogFileAccessEvent, Event)
        assert isinstance(self.jsonLogFileAccessEvent, MainClass)
        assert isinstance(self.jsonLogFileAccessEvent, Exception)

        assert self.jsonLogFileAccessEvent.id == 1
        assert self.jsonLogFileAccessEvent.accessorName == "audit_service"
        assert self.jsonLogFileAccessEvent.accessType == "inspect"
        assert self.jsonLogFileAccessEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileAccessEvent.targetFileName == "report.log"
        assert self.jsonLogFileAccessEvent.targetFileSize == 100
        assert self.jsonLogFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileAccessEvent.targetId == 42
        assert self.jsonLogFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileAccessEvent.eventType == "jsonLogFileAccessEvent"
        assert self.jsonLogFileAccessEvent.classType == "JsonLogFileAccessEvent"
        assert self.jsonLogFileAccessEvent.className == "JsonLogFileAccessEvent"
        assert self.jsonLogFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileAccessEvent"
        assert defaultEvent.event == "json log file access event"
        assert defaultEvent.classType == "JsonLogFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileAccessEvent.to_dict()
        createdEvent = JsonLogFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileAccessEvent.to_json()
        createdEvent = JsonLogFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileAccessEvent)
        assert createdEvent.accessorName == self.jsonLogFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonLogFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileAccessEvent.to_bytes()
        createdEvent = JsonLogFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileAccessEvent)
        assert createdEvent.accessorName == self.jsonLogFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonLogFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.jsonLogFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.jsonLogFileAccessEvent.accessorName = "monitor_node"
        assert self.jsonLogFileAccessEvent.accessorName == "monitor_node"

        self.jsonLogFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileAccessEvent.accessorName = "blocked"
        self.jsonLogFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.jsonLogFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.jsonLogFileAccessEvent.accessType = "verify"
        assert self.jsonLogFileAccessEvent.accessType == "verify"

        self.jsonLogFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileAccessEvent.accessType = "blocked"
        self.jsonLogFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.jsonLogFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.jsonLogFileAccessEvent, "_accessorName", new=123):
            assert self.jsonLogFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.jsonLogFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.jsonLogFileAccessEvent, "_accessType", new=123):
            assert self.jsonLogFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileAccessEvent.update(updateData) == True
        assert self.jsonLogFileAccessEvent.id == 99
        assert self.jsonLogFileAccessEvent.accessorName == "security_daemon"
        assert self.jsonLogFileAccessEvent.accessType == "verify"
        assert self.jsonLogFileAccessEvent.targetId == 88

        assert self.jsonLogFileAccessEvent.update(False) == False
        assert self.jsonLogFileAccessEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileAccessEvent._readOnly = True
        assert self.jsonLogFileAccessEvent.update(updateData) == False
        self.jsonLogFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileAccessEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.jsonLogFileAccessEvent.from_dict(data) == True
        assert self.jsonLogFileAccessEvent.accessorName == "cli_inspector"
        assert self.jsonLogFileAccessEvent.accessType == "read"

        assert self.jsonLogFileAccessEvent.from_dict(False) == False
        assert self.jsonLogFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileAccessEvent._readOnly = True
        assert self.jsonLogFileAccessEvent.from_dict(data) == False
        self.jsonLogFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileAccessEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileAccessEvent.set_target_from_file, self.jsonLogFileAccessEvent.set_target_from_instance):
            self.jsonLogFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessEvent.targetId == 55
            assert self.jsonLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileAccessEvent.targetClassId == 12
            assert self.jsonLogFileAccessEvent.targetClassCode == 0x120
            assert self.jsonLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileAccessEvent.targetId == 55
            assert self.jsonLogFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileAccessEvent.lock()
        assert self.jsonLogFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileAccessEvent.update({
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
        assert self.jsonLogFileAccessEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileAccessEvent.targetFileName == "updated.log"
        assert self.jsonLogFileAccessEvent.targetFileSize == 88
        assert self.jsonLogFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileAccessEvent.targetId == 43
        assert self.jsonLogFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileAccessEvent, attrName, new=badValue):
                assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False
                assert self.jsonLogFileAccessEvent.to_dict() == {}
                assert str(self.jsonLogFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileAccessEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessEvent_identity",
            event="json log file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of json log file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file access event_identity",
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
                JsonLogFileAccessEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileAccessEvent.__init_from_json__(instance.to_json()),
                JsonLogFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileAccessEvent, FileEvent)
        assert isinstance(self.jsonLogFileAccessEvent, FileAccessEvent)
        assert isinstance(self.jsonLogFileAccessEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileAccessEvent, JsonFileAccessEvent)
        assert isinstance(self.jsonLogFileAccessEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileAccessEvent, LogFileAccessEvent)
        assert isinstance(self.jsonLogFileAccessEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileAccessEvent.set_target_from_file, self.jsonLogFileAccessEvent.set_target_from_instance):
            self.jsonLogFileAccessEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessEvent.targetJsonIsValid == True
            assert self.jsonLogFileAccessEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileAccessEvent.targetJsonLength == 2

            checksum = self.jsonLogFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAccessEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileAccessEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileAccessEvent, attrName, newValue)
            assert getattr(self.jsonLogFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAccessEvent, attrName, badValue)

            assert getattr(self.jsonLogFileAccessEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAccessEvent, attrName)
            assert getattr(self.jsonLogFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False
            assert self.jsonLogFileAccessEvent.to_dict() == {}
            assert str(self.jsonLogFileAccessEvent) == "class not conform"

            setattr(self.jsonLogFileAccessEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileAccessEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileAccessEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAccessEvent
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

        for setTarget in (self.jsonLogFileAccessEvent.set_target_from_file, self.jsonLogFileAccessEvent.set_target_from_instance):
            self.jsonLogFileAccessEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessEvent.targetLogIsValid == True
            assert self.jsonLogFileAccessEvent.targetLogEntryCount == 2
            assert self.jsonLogFileAccessEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileAccessEvent.targetLogIsValid == False
            assert self.jsonLogFileAccessEvent.targetLogEntryCount == 2
            assert self.jsonLogFileAccessEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAccessEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileAccessEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAccessEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileAccessEvent, attrName, newValue)
            assert getattr(self.jsonLogFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAccessEvent, attrName, badValue)

            assert getattr(self.jsonLogFileAccessEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAccessEvent, attrName)
            assert getattr(self.jsonLogFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False
            assert self.jsonLogFileAccessEvent.to_dict() == {}
            assert str(self.jsonLogFileAccessEvent) == "class not conform"

            setattr(self.jsonLogFileAccessEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileAccessEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileAccessEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAccessEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileAccessEvent.to_dict()
        checksum = self.jsonLogFileAccessEvent.checksum

        assert self.jsonLogFileAccessEvent.update("not_a_dict") == False
        assert self.jsonLogFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileAccessEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileAccessEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAccessEvent.checksum == checksum

        with mock.patch.object(JsonFileAccessEvent, "to_dict", return_value=False):
            assert self.jsonLogFileAccessEvent.to_dict() == {}
        with mock.patch.object(JsonFileAccessEvent, "from_dict", return_value=False):
            assert self.jsonLogFileAccessEvent.from_dict(data) == False
        with mock.patch.object(JsonFileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileAccessEvent.check_attributes_conformity() == False

        self.jsonLogFileAccessEvent.lock()
        assert self.jsonLogFileAccessEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAccessEvent.from_dict(data) == False