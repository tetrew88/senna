"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *

class Test_toolTagsEvent_u(unittest.TestCase):
    """
        testing class of the ToolTagsEvent

            attribute:
                toolTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolTagsEvent = ToolTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolTagsEvent",
            event="tool tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolTagsEvent, ToolTagsEvent)
        assert isinstance(self.toolTagsEvent, ClassTagsEvent)
        assert isinstance(self.toolTagsEvent, ToolEvent)
        assert isinstance(self.toolTagsEvent, ClassEvent)
        assert isinstance(self.toolTagsEvent, Event)
        assert isinstance(self.toolTagsEvent, MainClass)
        assert isinstance(self.toolTagsEvent, Exception)

        assert self.toolTagsEvent.id == 1
        assert self.toolTagsEvent.tagAction == "added"
        assert self.toolTagsEvent.targetTag == "critical_sensor"
        assert self.toolTagsEvent.targetToolId == 100
        assert self.toolTagsEvent.targetToolType == "systemTool"
        assert self.toolTagsEvent.targetToolName == "system scanner"
        assert self.toolTagsEvent.targetToolVersion == "2.0.1"
        assert self.toolTagsEvent.targetId == 42
        assert self.toolTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolTagsEvent.targetClassName == "TestTargetTool"
        assert self.toolTagsEvent.targetClassId == 10
        assert self.toolTagsEvent.targetClassCode == 0x100
        assert self.toolTagsEvent.eventType == "toolTagsEvent"
        assert self.toolTagsEvent.event == "tool tags event"
        assert self.toolTagsEvent.classType == "ToolTagsEvent"
        assert self.toolTagsEvent.className == "ToolTagsEvent"
        assert self.toolTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolTagsEvent = ToolTagsEvent(readOnly=False)
        assert defaultToolTagsEvent.id == 0
        assert defaultToolTagsEvent.tagAction == ""
        assert defaultToolTagsEvent.targetTag == ""
        assert defaultToolTagsEvent.targetId == 0
        assert defaultToolTagsEvent.targetClassUuid == ""
        assert defaultToolTagsEvent.eventType == "toolTagsEvent"
        assert defaultToolTagsEvent.event == "tool tags event"
        assert defaultToolTagsEvent.classType == "ToolTagsEvent"
        assert defaultToolTagsEvent.className == "ToolTagsEvent"
        assert defaultToolTagsEvent.isConform == True

        with self.assertRaises(ToolTagsEvent):
            raise defaultToolTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultToolTagsEvent
        with self.assertRaises(ToolEvent):
            raise defaultToolTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultToolTagsEvent

        with self.assertRaises(Event):
            raise defaultToolTagsEvent

        with self.assertRaises(TypeError):
            ToolTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolTagsEvent.to_dict()
        createdEvent = ToolTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ToolTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolTagsEvent.to_json()
        createdEvent = ToolTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolTagsEvent)
        assert createdEvent.id == self.toolTagsEvent.id
        assert createdEvent.tagAction == self.toolTagsEvent.tagAction
        assert createdEvent.targetTag == self.toolTagsEvent.targetTag
        assert createdEvent.targetId == self.toolTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ToolTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolTagsEvent.to_bytes()
        createdEvent = ToolTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolTagsEvent)
        assert createdEvent.id == self.toolTagsEvent.id
        assert createdEvent.tagAction == self.toolTagsEvent.tagAction
        assert createdEvent.targetTag == self.toolTagsEvent.targetTag
        assert createdEvent.targetId == self.toolTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ToolTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.toolTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.toolTagsEvent.tagAction = "removed"
        assert self.toolTagsEvent.tagAction == "removed"

        self.toolTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolTagsEvent.tagAction = "updated"
        self.toolTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.toolTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.toolTagsEvent.targetTag = "maintenance_mode"
        assert self.toolTagsEvent.targetTag == "maintenance_mode"

        self.toolTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolTagsEvent.targetTag = "blocked"
        self.toolTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.toolTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.toolTagsEvent, "_tagAction", new=123):
            assert self.toolTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.toolTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.toolTagsEvent, "_targetTag", new=123):
            assert self.toolTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolTagsEvent.check_attributes_conformity() == False

        with patch.object(self.toolTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.toolTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolTagsEvent.update(updateData) == True
        assert self.toolTagsEvent.id == 99
        assert self.toolTagsEvent.tagAction == "removed"
        assert self.toolTagsEvent.targetTag == "obsolete_tag"
        assert self.toolTagsEvent.targetId == 88

        assert self.toolTagsEvent.update(False) == False
        assert self.toolTagsEvent.update({"unknownOnly": 123}) == False

        self.toolTagsEvent._readOnly = True
        assert self.toolTagsEvent.update(updateData) == False
        self.toolTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.toolTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolTagsEvent, 'check_conformity', return_value=False):
            assert self.toolTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.toolTagsEvent.from_dict(data) == True
        assert self.toolTagsEvent.tagAction == "updated"
        assert self.toolTagsEvent.targetTag == "new_tag"

        assert self.toolTagsEvent.from_dict(False) == False
        assert self.toolTagsEvent.from_dict({"bad": "dict"}) == False

        self.toolTagsEvent._readOnly = True
        assert self.toolTagsEvent.from_dict(data) == False
        self.toolTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolTagsEvent, 'check_conformity', return_value=False):
            assert str(self.toolTagsEvent) == "class not conform"


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = Tool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.toolTagsEvent.set_target_from_tool, self.toolTagsEvent.set_target_from_instance):
            self.toolTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolTagsEvent.targetId == 55
            assert self.toolTagsEvent.targetClassUuid == sourceTool.uuid
            assert self.toolTagsEvent.targetClassName == "CustomTool"
            assert self.toolTagsEvent.targetClassId == 12
            assert self.toolTagsEvent.targetClassCode == 0x120
            assert self.toolTagsEvent.targetToolId == 77
            assert self.toolTagsEvent.targetToolType == "customTool"
            assert self.toolTagsEvent.targetToolName == "custom scanner"
            assert self.toolTagsEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolTagsEvent.targetId == 55
            assert self.toolTagsEvent.targetToolId == 77

        self.toolTagsEvent.lock()
        assert self.toolTagsEvent.set_target_from_tool(sourceTool) == False
        assert self.toolTagsEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolTagsEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolTagsEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolTagsEvent.targetToolId == 88
        assert self.toolTagsEvent.targetToolType == "updatedTool"
        assert self.toolTagsEvent.targetToolName == "updated name"
        assert self.toolTagsEvent.targetToolVersion == "2.0.4"
        assert self.toolTagsEvent.targetId == 43
        assert self.toolTagsEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolTagsEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolTagsEvent, attrName, new=badValue):
                assert self.toolTagsEvent.check_attributes_conformity() == False
                assert self.toolTagsEvent.to_dict() == {}
                assert str(self.toolTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolTagsEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolTagsEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="toolTagsEvent_identity",
            event="tool tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTagsEvent_identity",
            description="instance of tool tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool tags event_identity",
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
                ToolTagsEvent.__init_from_dict__(instance.to_dict()),
                ToolTagsEvent.__init_from_json__(instance.to_json()),
                ToolTagsEvent.__init_from_bytes__(instance.to_bytes())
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
