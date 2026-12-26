"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateEvent import *

class Test_jsonLogFileStateEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileStateEvent

            attribute:
                jsonLogFileStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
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
        self.jsonLogFileStateEvent = JsonLogFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="jsonLogFileStateEvent",
            event="json log file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileStateEvent, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileStateEvent, ClassStateEvent)
        assert isinstance(self.jsonLogFileStateEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStateEvent, ClassEvent)
        assert isinstance(self.jsonLogFileStateEvent, Event)
        assert isinstance(self.jsonLogFileStateEvent, MainClass)
        assert isinstance(self.jsonLogFileStateEvent, Exception)

        assert self.jsonLogFileStateEvent.id == 1
        assert self.jsonLogFileStateEvent.stateName == "isActive"
        assert self.jsonLogFileStateEvent.oldState == "False"
        assert self.jsonLogFileStateEvent.newState == "True"
        assert self.jsonLogFileStateEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileStateEvent.targetFileName == "report.log"
        assert self.jsonLogFileStateEvent.targetFileSize == 100
        assert self.jsonLogFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileStateEvent.targetId == 42
        assert self.jsonLogFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileStateEvent.eventType == "jsonLogFileStateEvent"
        assert self.jsonLogFileStateEvent.classType == "JsonLogFileStateEvent"
        assert self.jsonLogFileStateEvent.className == "JsonLogFileStateEvent"
        assert self.jsonLogFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileStateEvent"
        assert defaultEvent.event == "json log file state event"
        assert defaultEvent.classType == "JsonLogFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileStateEvent.to_dict()
        createdEvent = JsonLogFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileStateEvent.to_json()
        createdEvent = JsonLogFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileStateEvent)
        assert createdEvent.stateName == self.jsonLogFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonLogFileStateEvent.oldState
        assert createdEvent.newState == self.jsonLogFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileStateEvent.to_bytes()
        createdEvent = JsonLogFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileStateEvent)
        assert createdEvent.stateName == self.jsonLogFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonLogFileStateEvent.oldState
        assert createdEvent.newState == self.jsonLogFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.jsonLogFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.jsonLogFileStateEvent.stateName = "readOnly"
        assert self.jsonLogFileStateEvent.stateName == "readOnly"

        self.jsonLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileStateEvent.stateName = "blocked"
        self.jsonLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.jsonLogFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.jsonLogFileStateEvent.oldState = "1"
        assert self.jsonLogFileStateEvent.oldState == "1"

        self.jsonLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileStateEvent.oldState = "blocked"
        self.jsonLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.jsonLogFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.jsonLogFileStateEvent.newState = "3"
        assert self.jsonLogFileStateEvent.newState == "3"

        self.jsonLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileStateEvent.newState = "blocked"
        self.jsonLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.jsonLogFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.jsonLogFileStateEvent, "_stateName", new=123):
            assert self.jsonLogFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.jsonLogFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.jsonLogFileStateEvent, "_oldState", new=123):
            assert self.jsonLogFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.jsonLogFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.jsonLogFileStateEvent, "_newState", new=123):
            assert self.jsonLogFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileStateEvent.update(updateData) == True
        assert self.jsonLogFileStateEvent.id == 99
        assert self.jsonLogFileStateEvent.stateName == "classLevel"
        assert self.jsonLogFileStateEvent.oldState == "1"
        assert self.jsonLogFileStateEvent.newState == "3"
        assert self.jsonLogFileStateEvent.targetId == 88

        assert self.jsonLogFileStateEvent.update(False) == False
        assert self.jsonLogFileStateEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileStateEvent._readOnly = True
        assert self.jsonLogFileStateEvent.update(updateData) == False
        self.jsonLogFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileStateEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.jsonLogFileStateEvent.from_dict(data) == True
        assert self.jsonLogFileStateEvent.stateName == "priority"
        assert self.jsonLogFileStateEvent.oldState == "0"
        assert self.jsonLogFileStateEvent.newState == "2"

        assert self.jsonLogFileStateEvent.from_dict(False) == False
        assert self.jsonLogFileStateEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileStateEvent._readOnly = True
        assert self.jsonLogFileStateEvent.from_dict(data) == False
        self.jsonLogFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileStateEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileStateEvent.set_target_from_file, self.jsonLogFileStateEvent.set_target_from_instance):
            self.jsonLogFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateEvent.targetId == 55
            assert self.jsonLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileStateEvent.targetClassId == 12
            assert self.jsonLogFileStateEvent.targetClassCode == 0x120
            assert self.jsonLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileStateEvent.targetId == 55
            assert self.jsonLogFileStateEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileStateEvent.lock()
        assert self.jsonLogFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileStateEvent.update({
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
        assert self.jsonLogFileStateEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileStateEvent.targetFileName == "updated.log"
        assert self.jsonLogFileStateEvent.targetFileSize == 88
        assert self.jsonLogFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileStateEvent.targetId == 43
        assert self.jsonLogFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileStateEvent, attrName, new=badValue):
                assert self.jsonLogFileStateEvent.check_attributes_conformity() == False
                assert self.jsonLogFileStateEvent.to_dict() == {}
                assert str(self.jsonLogFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileStateEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateEvent_identity",
            event="json log file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of json log file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file state event_identity",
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
                JsonLogFileStateEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileStateEvent.__init_from_json__(instance.to_json()),
                JsonLogFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileStateEvent, FileEvent)
        assert isinstance(self.jsonLogFileStateEvent, FileStateEvent)
        assert isinstance(self.jsonLogFileStateEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileStateEvent, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileStateEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileStateEvent, LogFileStateEvent)
        assert isinstance(self.jsonLogFileStateEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileStateEvent.set_target_from_file, self.jsonLogFileStateEvent.set_target_from_instance):
            self.jsonLogFileStateEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateEvent.targetJsonIsValid == True
            assert self.jsonLogFileStateEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileStateEvent.targetJsonLength == 2

            checksum = self.jsonLogFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStateEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileStateEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileStateEvent, attrName, newValue)
            assert getattr(self.jsonLogFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStateEvent, attrName, badValue)

            assert getattr(self.jsonLogFileStateEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStateEvent, attrName)
            assert getattr(self.jsonLogFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False
            assert self.jsonLogFileStateEvent.to_dict() == {}
            assert str(self.jsonLogFileStateEvent) == "class not conform"

            setattr(self.jsonLogFileStateEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileStateEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileStateEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStateEvent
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

        for setTarget in (self.jsonLogFileStateEvent.set_target_from_file, self.jsonLogFileStateEvent.set_target_from_instance):
            self.jsonLogFileStateEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateEvent.targetLogIsValid == True
            assert self.jsonLogFileStateEvent.targetLogEntryCount == 2
            assert self.jsonLogFileStateEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileStateEvent.targetLogIsValid == False
            assert self.jsonLogFileStateEvent.targetLogEntryCount == 2
            assert self.jsonLogFileStateEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStateEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileStateEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStateEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileStateEvent, attrName, newValue)
            assert getattr(self.jsonLogFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStateEvent, attrName, badValue)

            assert getattr(self.jsonLogFileStateEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStateEvent, attrName)
            assert getattr(self.jsonLogFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False
            assert self.jsonLogFileStateEvent.to_dict() == {}
            assert str(self.jsonLogFileStateEvent) == "class not conform"

            setattr(self.jsonLogFileStateEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileStateEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileStateEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStateEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileStateEvent.to_dict()
        checksum = self.jsonLogFileStateEvent.checksum

        assert self.jsonLogFileStateEvent.update("not_a_dict") == False
        assert self.jsonLogFileStateEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileStateEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileStateEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStateEvent.checksum == checksum

        with mock.patch.object(JsonFileStateEvent, "to_dict", return_value=False):
            assert self.jsonLogFileStateEvent.to_dict() == {}
        with mock.patch.object(JsonFileStateEvent, "from_dict", return_value=False):
            assert self.jsonLogFileStateEvent.from_dict(data) == False
        with mock.patch.object(JsonFileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileStateEvent.check_attributes_conformity() == False

        self.jsonLogFileStateEvent.lock()
        assert self.jsonLogFileStateEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStateEvent.from_dict(data) == False