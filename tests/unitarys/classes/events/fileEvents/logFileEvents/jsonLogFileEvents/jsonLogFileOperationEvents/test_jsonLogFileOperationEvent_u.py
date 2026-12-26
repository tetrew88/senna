"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileOperationEvent import *

class Test_jsonLogFileOperationEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileOperationEvent

            attribute:
                jsonLogFileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileOperationEvent = JsonLogFileOperationEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileOperationEvent",
            event="json log file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileOperationEvent, JsonLogFileOperationEvent)
        assert isinstance(self.jsonLogFileOperationEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileOperationEvent, ClassEvent)
        assert isinstance(self.jsonLogFileOperationEvent, Event)
        assert isinstance(self.jsonLogFileOperationEvent, MainClass)
        assert isinstance(self.jsonLogFileOperationEvent, Exception)

        assert self.jsonLogFileOperationEvent.id == 1
        assert self.jsonLogFileOperationEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileOperationEvent.fileAction == "read"
        assert self.jsonLogFileOperationEvent.targetFileSize == 100
        assert self.jsonLogFileOperationEvent.targetFileName == "report.log"
        assert self.jsonLogFileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileOperationEvent.targetId == 42
        assert self.jsonLogFileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileOperationEvent.eventType == "jsonLogFileOperationEvent"
        assert self.jsonLogFileOperationEvent.event == "json log file operation event"
        assert self.jsonLogFileOperationEvent.classType == "JsonLogFileOperationEvent"
        assert self.jsonLogFileOperationEvent.className == "JsonLogFileOperationEvent"
        assert self.jsonLogFileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileOperationEvent"
        assert defaultEvt.event == "json log file operation event"
        assert defaultEvt.classType == "JsonLogFileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileOperationEvent.to_dict()
        createdEvent = JsonLogFileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileOperationEvent.to_json()
        createdEvent = JsonLogFileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileOperationEvent.to_bytes()
        createdEvent = JsonLogFileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileOperationEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.jsonLogFileOperationEvent.targetFilePath == "data/report.log"

    def test_targetFilePath_setter(self):
        self.jsonLogFileOperationEvent.targetFilePath = "updated"
        assert self.jsonLogFileOperationEvent.targetFilePath == "updated"

        self.jsonLogFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileOperationEvent.targetFilePath = "blocked"
        self.jsonLogFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.jsonLogFileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.jsonLogFileOperationEvent.fileAction = "updated"
        assert self.jsonLogFileOperationEvent.fileAction == "updated"

        self.jsonLogFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileOperationEvent.fileAction = "blocked"
        self.jsonLogFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.jsonLogFileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.jsonLogFileOperationEvent, "_targetFilePath", new=123):
            assert self.jsonLogFileOperationEvent.check_targetFilePath_conformity() == False
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileOperationEvent.to_dict() == {}
            assert str(self.jsonLogFileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.jsonLogFileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.jsonLogFileOperationEvent, "_fileAction", new=123):
            assert self.jsonLogFileOperationEvent.check_fileAction_conformity() == False
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileOperationEvent.to_dict() == {}
            assert str(self.jsonLogFileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileOperationEvent.update(updateData) == True
        assert self.jsonLogFileOperationEvent.id == 99
        assert self.jsonLogFileOperationEvent.targetFilePath == "updated_path"
        assert self.jsonLogFileOperationEvent.fileAction == "updated_fileAction"
        assert self.jsonLogFileOperationEvent.targetId == 88

        assert self.jsonLogFileOperationEvent.update(False) == False
        assert self.jsonLogFileOperationEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileOperationEvent._readOnly = True
        assert self.jsonLogFileOperationEvent.update(updateData) == False
        self.jsonLogFileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.jsonLogFileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonLogFileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.jsonLogFileOperationEvent.from_dict(data) == True
        assert self.jsonLogFileOperationEvent.targetFilePath == "loaded_path"
        assert self.jsonLogFileOperationEvent.fileAction == "loaded_fileAction"

        assert self.jsonLogFileOperationEvent.from_dict(False) == False
        assert self.jsonLogFileOperationEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileOperationEvent._readOnly = True
        assert self.jsonLogFileOperationEvent.from_dict(data) == False
        self.jsonLogFileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.log" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.jsonLogFileOperationEvent.set_target_from_file, self.jsonLogFileOperationEvent.set_target_from_instance):
            self.jsonLogFileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileOperationEvent.targetId == 55
            assert self.jsonLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileOperationEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileOperationEvent.targetClassId == 12
            assert self.jsonLogFileOperationEvent.targetClassCode == 0x120
            assert self.jsonLogFileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileOperationEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonLogFileOperationEvent.lock()
        assert self.jsonLogFileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileOperationEvent.update({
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
        assert self.jsonLogFileOperationEvent.targetFileSize == 88
        assert self.jsonLogFileOperationEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileOperationEvent.targetFileName == "updated.log"
        assert self.jsonLogFileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileOperationEvent.targetId == 43
        assert self.jsonLogFileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="json log file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of json log file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file operation event_identity",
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
                JsonLogFileOperationEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileOperationEvent.__init_from_json__(instance.to_json()),
                JsonLogFileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileOperationEvent, FileEvent)
        assert isinstance(self.jsonLogFileOperationEvent, FileOperationEvent)
        assert isinstance(self.jsonLogFileOperationEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileOperationEvent, JsonFileOperationEvent)
        assert isinstance(self.jsonLogFileOperationEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileOperationEvent, LogFileOperationEvent)
        assert isinstance(self.jsonLogFileOperationEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileOperationEvent.set_target_from_file, self.jsonLogFileOperationEvent.set_target_from_instance):
            self.jsonLogFileOperationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileOperationEvent.targetJsonIsValid == True
            assert self.jsonLogFileOperationEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileOperationEvent.targetJsonLength == 2

            checksum = self.jsonLogFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileOperationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileOperationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileOperationEvent, attrName, newValue)
            assert getattr(self.jsonLogFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileOperationEvent, attrName, badValue)

            assert getattr(self.jsonLogFileOperationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileOperationEvent, attrName)
            assert getattr(self.jsonLogFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileOperationEvent.to_dict() == {}
            assert str(self.jsonLogFileOperationEvent) == "class not conform"

            setattr(self.jsonLogFileOperationEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileOperationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileOperationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileOperationEvent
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

        for setTarget in (self.jsonLogFileOperationEvent.set_target_from_file, self.jsonLogFileOperationEvent.set_target_from_instance):
            self.jsonLogFileOperationEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileOperationEvent.targetLogIsValid == True
            assert self.jsonLogFileOperationEvent.targetLogEntryCount == 2
            assert self.jsonLogFileOperationEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileOperationEvent.targetLogIsValid == False
            assert self.jsonLogFileOperationEvent.targetLogEntryCount == 2
            assert self.jsonLogFileOperationEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileOperationEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileOperationEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileOperationEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileOperationEvent, attrName, newValue)
            assert getattr(self.jsonLogFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileOperationEvent, attrName, badValue)

            assert getattr(self.jsonLogFileOperationEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileOperationEvent, attrName)
            assert getattr(self.jsonLogFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonLogFileOperationEvent.to_dict() == {}
            assert str(self.jsonLogFileOperationEvent) == "class not conform"

            setattr(self.jsonLogFileOperationEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileOperationEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileOperationEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileOperationEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileOperationEvent.to_dict()
        checksum = self.jsonLogFileOperationEvent.checksum

        assert self.jsonLogFileOperationEvent.update("not_a_dict") == False
        assert self.jsonLogFileOperationEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileOperationEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileOperationEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileOperationEvent.checksum == checksum

        with mock.patch.object(JsonFileOperationEvent, "to_dict", return_value=False):
            assert self.jsonLogFileOperationEvent.to_dict() == {}
        with mock.patch.object(JsonFileOperationEvent, "from_dict", return_value=False):
            assert self.jsonLogFileOperationEvent.from_dict(data) == False
        with mock.patch.object(JsonFileOperationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileOperationEvent.check_attributes_conformity() == False

        self.jsonLogFileOperationEvent.lock()
        assert self.jsonLogFileOperationEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileOperationEvent.from_dict(data) == False