"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.fileToolEvents.jsonFileToolEvents.jsonFileToolEvent import *

class Test_jsonFileToolEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileToolEvent

            attribute:
                jsonFileToolEvent: class to test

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
        self.jsonFileToolEvent = JsonFileToolEvent(
            id=1,
            filePath="data/report.json",
            fileAction="read",
            targetToolId=100,
            targetToolType="jsonFileTool",
            targetToolName="json file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileToolEvent",
            event="json file tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonFileToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileToolEvent, JsonFileToolEvent)
        assert isinstance(self.jsonFileToolEvent, FileToolEvent)
        assert isinstance(self.jsonFileToolEvent, ToolEvent)
        assert isinstance(self.jsonFileToolEvent, ClassEvent)
        assert isinstance(self.jsonFileToolEvent, Event)
        assert isinstance(self.jsonFileToolEvent, MainClass)
        assert isinstance(self.jsonFileToolEvent, Exception)

        assert self.jsonFileToolEvent.id == 1
        assert self.jsonFileToolEvent.filePath == "data/report.json"
        assert self.jsonFileToolEvent.fileAction == "read"
        assert self.jsonFileToolEvent.targetToolId == 100
        assert self.jsonFileToolEvent.targetToolType == "jsonFileTool"
        assert self.jsonFileToolEvent.targetToolName == "json file manager"
        assert self.jsonFileToolEvent.targetToolVersion == "2.0.1"
        assert self.jsonFileToolEvent.targetId == 42
        assert self.jsonFileToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileToolEvent.eventType == "jsonFileToolEvent"
        assert self.jsonFileToolEvent.event == "json file tool event"
        assert self.jsonFileToolEvent.classType == "JsonFileToolEvent"
        assert self.jsonFileToolEvent.className == "JsonFileToolEvent"
        assert self.jsonFileToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.filePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileToolEvent"
        assert defaultEvt.event == "json file tool event"
        assert defaultEvt.classType == "JsonFileToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileToolEvent):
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
            JsonFileToolEvent(filePath=123)
        with self.assertRaises(TypeError):
            JsonFileToolEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileToolEvent.to_dict()
        createdEvent = JsonFileToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.filePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileToolEvent.__init_from_dict__({"filePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileToolEvent.to_json()
        createdEvent = JsonFileToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileToolEvent.__init_from_json__(json.dumps({"filePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileToolEvent.to_bytes()
        createdEvent = JsonFileToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileToolEvent.__init_from_bytes__(json.dumps({"filePath": "data/report.json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_filePath(self):
        assert self.jsonFileToolEvent.filePath == "data/report.json"

    def test_filePath_setter(self):
        self.jsonFileToolEvent.filePath = "updated"
        assert self.jsonFileToolEvent.filePath == "updated"

        self.jsonFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileToolEvent.filePath = "blocked"
        self.jsonFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileToolEvent.filePath = 123

    def test_fileAction(self):
        assert self.jsonFileToolEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.jsonFileToolEvent.fileAction = "updated"
        assert self.jsonFileToolEvent.fileAction == "updated"

        self.jsonFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileToolEvent.fileAction = "blocked"
        self.jsonFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileToolEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_filePath_conformity(self):
        assert self.jsonFileToolEvent.check_filePath_conformity() == True
        with mock.patch.object(self.jsonFileToolEvent, "_filePath", new=123):
            assert self.jsonFileToolEvent.check_filePath_conformity() == False
            assert self.jsonFileToolEvent.check_attributes_conformity() == False
            assert self.jsonFileToolEvent.to_dict() == {}
            assert str(self.jsonFileToolEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.jsonFileToolEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.jsonFileToolEvent, "_fileAction", new=123):
            assert self.jsonFileToolEvent.check_fileAction_conformity() == False
            assert self.jsonFileToolEvent.check_attributes_conformity() == False
            assert self.jsonFileToolEvent.to_dict() == {}
            assert str(self.jsonFileToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonFileToolEvent.check_attributes_conformity() == True

        with patch.object(FileToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "filePath": "updated_filePath",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileToolEvent.update(updateData) == True
        assert self.jsonFileToolEvent.id == 99
        assert self.jsonFileToolEvent.filePath == "updated_filePath"
        assert self.jsonFileToolEvent.fileAction == "updated_fileAction"
        assert self.jsonFileToolEvent.targetId == 88

        assert self.jsonFileToolEvent.update(False) == False
        assert self.jsonFileToolEvent.update({"unknownOnly": 123}) == False

        self.jsonFileToolEvent._readOnly = True
        assert self.jsonFileToolEvent.update(updateData) == False
        self.jsonFileToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileToolEvent.to_dict()
        assert data["filePath"] == "data/report.json"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.jsonFileToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonFileToolEvent.to_dict()
        data["filePath"] = "loaded_filePath"
        data["fileAction"] = "loaded_fileAction"
        assert self.jsonFileToolEvent.from_dict(data) == True
        assert self.jsonFileToolEvent.filePath == "loaded_filePath"
        assert self.jsonFileToolEvent.fileAction == "loaded_fileAction"

        assert self.jsonFileToolEvent.from_dict(False) == False
        assert self.jsonFileToolEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileToolEvent._readOnly = True
        assert self.jsonFileToolEvent.from_dict(data) == False
        self.jsonFileToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileToolEvent)
        assert "id: 1" in strOutput
        assert "filePath: data/report.json" in strOutput
        assert "fileAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = JsonFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.jsonFileToolEvent.set_target_from_tool, self.jsonFileToolEvent.set_target_from_instance):
            self.jsonFileToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.jsonFileToolEvent.targetId == 55
            assert self.jsonFileToolEvent.targetClassUuid == sourceTool.uuid
            assert self.jsonFileToolEvent.targetClassName == "CustomTool"
            assert self.jsonFileToolEvent.targetClassId == 12
            assert self.jsonFileToolEvent.targetClassCode == 0x120
            assert self.jsonFileToolEvent.targetToolId == 77
            assert self.jsonFileToolEvent.targetToolType == "customTool"
            assert self.jsonFileToolEvent.targetToolName == "custom scanner"
            assert self.jsonFileToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.jsonFileToolEvent.targetId == 55
            assert self.jsonFileToolEvent.targetToolId == 77

        self.jsonFileToolEvent.lock()
        assert self.jsonFileToolEvent.set_target_from_tool(sourceTool) == False
        assert self.jsonFileToolEvent.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = JsonFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.jsonFileToolEvent.set_target_from_tool(brokenTool) == False
            assert self.jsonFileToolEvent.set_target_from_instance(brokenTool) == False

        assert self.jsonFileToolEvent.targetId == 42
        assert self.jsonFileToolEvent.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.jsonFileToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "jsonFileTool"
        assert data["targetToolName"] == "json file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = JsonFileToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "jsonFileTool"
        assert rebuilt.targetToolName == "json file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.jsonFileToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileToolEvent.targetToolId == 88
        assert self.jsonFileToolEvent.targetToolType == "updatedTool"
        assert self.jsonFileToolEvent.targetToolName == "updated name"
        assert self.jsonFileToolEvent.targetToolVersion == "2.0.4"
        assert self.jsonFileToolEvent.targetId == 43
        assert self.jsonFileToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileToolEvent(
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
            eventType="jsonFileToolEvent_identity",
            event="json file tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="JsonFileToolEvent_identity",
            description="instance of json file tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="JsonFileToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tool event_identity",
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
                JsonFileToolEvent.__init_from_dict__(instance.to_dict()),
                JsonFileToolEvent.__init_from_json__(instance.to_json()),
                JsonFileToolEvent.__init_from_bytes__(instance.to_bytes())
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
