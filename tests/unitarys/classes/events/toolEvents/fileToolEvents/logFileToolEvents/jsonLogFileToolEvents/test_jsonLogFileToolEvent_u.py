"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.jsonLogFileToolEvents.jsonLogFileToolEvent import *

class Test_jsonLogFileToolEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileToolEvent

            attribute:
                jsonLogFileToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    filePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_filePath_conformity
                        check_fileAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileToolEvent = JsonLogFileToolEvent(
            id=1,
            filePath="data/report.log",
            fileAction="read",
            targetToolId=100,
            targetToolType="jsonLogFileTool",
            targetToolName="json log file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileToolEvent",
            event="json log file tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonLogFileToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileToolEvent, JsonLogFileToolEvent)
        assert isinstance(self.jsonLogFileToolEvent, JsonFileToolEvent)
        assert isinstance(self.jsonLogFileToolEvent, LogFileToolEvent)
        assert isinstance(self.jsonLogFileToolEvent, FileToolEvent)
        assert isinstance(self.jsonLogFileToolEvent, ToolEvent)
        assert isinstance(self.jsonLogFileToolEvent, ClassEvent)
        assert isinstance(self.jsonLogFileToolEvent, Event)
        assert isinstance(self.jsonLogFileToolEvent, MainClass)
        assert isinstance(self.jsonLogFileToolEvent, Exception)

        assert self.jsonLogFileToolEvent.id == 1
        assert self.jsonLogFileToolEvent.filePath == "data/report.log"
        assert self.jsonLogFileToolEvent.fileAction == "read"
        assert self.jsonLogFileToolEvent.targetToolId == 100
        assert self.jsonLogFileToolEvent.targetToolType == "jsonLogFileTool"
        assert self.jsonLogFileToolEvent.targetToolName == "json log file manager"
        assert self.jsonLogFileToolEvent.targetToolVersion == "2.0.1"
        assert self.jsonLogFileToolEvent.targetId == 42
        assert self.jsonLogFileToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileToolEvent.eventType == "jsonLogFileToolEvent"
        assert self.jsonLogFileToolEvent.event == "json log file tool event"
        assert self.jsonLogFileToolEvent.classType == "JsonLogFileToolEvent"
        assert self.jsonLogFileToolEvent.className == "JsonLogFileToolEvent"
        assert self.jsonLogFileToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.filePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileToolEvent"
        assert defaultEvt.event == "json log file tool event"
        assert defaultEvt.classType == "JsonLogFileToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileToolEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileToolEvent):
            raise defaultEvt
        with self.assertRaises(LogFileToolEvent):
            raise defaultEvt
        with self.assertRaises(FileToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileToolEvent(filePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileToolEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileToolEvent.to_dict()
        createdEvent = JsonLogFileToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileToolEvent)
        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, LogFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.filePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolEvent.__init_from_dict__({"filePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileToolEvent.to_json()
        createdEvent = JsonLogFileToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileToolEvent)
        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, LogFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolEvent.__init_from_json__(json.dumps({"filePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileToolEvent.to_bytes()
        createdEvent = JsonLogFileToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileToolEvent)
        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, LogFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.log"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolEvent.__init_from_bytes__(json.dumps({"filePath": "data/report.log"}).encode(BYTES_ENCODING))


    ###properties###
    def test_filePath(self):
        assert self.jsonLogFileToolEvent.filePath == "data/report.log"

    def test_filePath_setter(self):
        self.jsonLogFileToolEvent.filePath = "updated"
        assert self.jsonLogFileToolEvent.filePath == "updated"

        self.jsonLogFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileToolEvent.filePath = "blocked"
        self.jsonLogFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileToolEvent.filePath = 123

    def test_fileAction(self):
        assert self.jsonLogFileToolEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.jsonLogFileToolEvent.fileAction = "updated"
        assert self.jsonLogFileToolEvent.fileAction == "updated"

        self.jsonLogFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileToolEvent.fileAction = "blocked"
        self.jsonLogFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileToolEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_filePath_conformity(self):
        assert self.jsonLogFileToolEvent.check_filePath_conformity() == True
        with mock.patch.object(self.jsonLogFileToolEvent, "_filePath", new=123):
            assert self.jsonLogFileToolEvent.check_filePath_conformity() == False
            assert self.jsonLogFileToolEvent.check_attributes_conformity() == False
            assert self.jsonLogFileToolEvent.to_dict() == {}
            assert str(self.jsonLogFileToolEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.jsonLogFileToolEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.jsonLogFileToolEvent, "_fileAction", new=123):
            assert self.jsonLogFileToolEvent.check_fileAction_conformity() == False
            assert self.jsonLogFileToolEvent.check_attributes_conformity() == False
            assert self.jsonLogFileToolEvent.to_dict() == {}
            assert str(self.jsonLogFileToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileToolEvent.check_attributes_conformity() == True

        with patch.object(FileToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "filePath": "updated_filePath",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileToolEvent.update(updateData) == True
        assert self.jsonLogFileToolEvent.id == 99
        assert self.jsonLogFileToolEvent.filePath == "updated_filePath"
        assert self.jsonLogFileToolEvent.fileAction == "updated_fileAction"
        assert self.jsonLogFileToolEvent.targetId == 88

        assert self.jsonLogFileToolEvent.update(False) == False
        assert self.jsonLogFileToolEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileToolEvent._readOnly = True
        assert self.jsonLogFileToolEvent.update(updateData) == False
        self.jsonLogFileToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileToolEvent.to_dict()
        assert data["filePath"] == "data/report.log"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.jsonLogFileToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonLogFileToolEvent.to_dict()
        data["filePath"] = "loaded_filePath"
        data["fileAction"] = "loaded_fileAction"
        assert self.jsonLogFileToolEvent.from_dict(data) == True
        assert self.jsonLogFileToolEvent.filePath == "loaded_filePath"
        assert self.jsonLogFileToolEvent.fileAction == "loaded_fileAction"

        assert self.jsonLogFileToolEvent.from_dict(False) == False
        assert self.jsonLogFileToolEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileToolEvent._readOnly = True
        assert self.jsonLogFileToolEvent.from_dict(data) == False
        self.jsonLogFileToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileToolEvent)
        assert "id: 1" in strOutput
        assert "filePath: data/report.log" in strOutput
        assert "fileAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = JsonLogFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.jsonLogFileToolEvent.set_target_from_tool, self.jsonLogFileToolEvent.set_target_from_instance):
            self.jsonLogFileToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.jsonLogFileToolEvent.targetId == 55
            assert self.jsonLogFileToolEvent.targetClassUuid == sourceTool.uuid
            assert self.jsonLogFileToolEvent.targetClassName == "CustomTool"
            assert self.jsonLogFileToolEvent.targetClassId == 12
            assert self.jsonLogFileToolEvent.targetClassCode == 0x120
            assert self.jsonLogFileToolEvent.targetToolId == 77
            assert self.jsonLogFileToolEvent.targetToolType == "customTool"
            assert self.jsonLogFileToolEvent.targetToolName == "custom scanner"
            assert self.jsonLogFileToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget(JsonFileTool(id=9)) == False
            assert setTarget(LogFileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.jsonLogFileToolEvent.targetId == 55
            assert self.jsonLogFileToolEvent.targetToolId == 77

        self.jsonLogFileToolEvent.lock()
        assert self.jsonLogFileToolEvent.set_target_from_tool(sourceTool) == False
        assert self.jsonLogFileToolEvent.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = JsonLogFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.jsonLogFileToolEvent.set_target_from_tool(brokenTool) == False
            assert self.jsonLogFileToolEvent.set_target_from_instance(brokenTool) == False

        assert self.jsonLogFileToolEvent.targetId == 42
        assert self.jsonLogFileToolEvent.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.jsonLogFileToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "jsonLogFileTool"
        assert data["targetToolName"] == "json log file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = JsonLogFileToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "jsonLogFileTool"
        assert rebuilt.targetToolName == "json log file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.jsonLogFileToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonLogFileToolEvent.targetToolId == 88
        assert self.jsonLogFileToolEvent.targetToolType == "updatedTool"
        assert self.jsonLogFileToolEvent.targetToolName == "updated name"
        assert self.jsonLogFileToolEvent.targetToolVersion == "2.0.4"
        assert self.jsonLogFileToolEvent.targetId == 43
        assert self.jsonLogFileToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileToolEvent(
            filePath="_identity",
            fileAction="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="jsonLogFileToolEvent_identity",
            event="json log file tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="JsonLogFileToolEvent_identity",
            description="instance of json log file tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="JsonLogFileToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file tool event_identity",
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
                JsonLogFileToolEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileToolEvent.__init_from_json__(instance.to_json()),
                JsonLogFileToolEvent.__init_from_bytes__(instance.to_bytes())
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
