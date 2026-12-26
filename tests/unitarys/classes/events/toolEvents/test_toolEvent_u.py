"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolEvent import *

class Test_toolEvent_u(unittest.TestCase):
    """
        testing class of the ToolEvent

            attribute:
                toolEvent: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_targetToolId_conformity
                        check_targetToolType_conformity
                        check_targetToolName_conformity
                        check_targetToolVersion_conformity
                        check_attributes_conformity
                    set methods:
                        set_target_from_instance
                        set_target_from_tool
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.toolEvent = ToolEvent(
            id=1,
            targetToolId=100,
            targetToolType="sensorTool",
            targetToolName="class sensor",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="target-tool-uuid-1234",
            targetClassName="SensorTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolEvent",
            event="tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolEvent, ToolEvent)
        assert isinstance(self.toolEvent, ClassEvent)
        assert isinstance(self.toolEvent, Event)
        assert isinstance(self.toolEvent, MainClass)
        assert isinstance(self.toolEvent, Exception)

        assert self.toolEvent.targetToolId == 100
        assert self.toolEvent.targetToolType == "sensorTool"
        assert self.toolEvent.targetToolName == "class sensor"
        assert self.toolEvent.targetToolVersion == "2.0.1"
        assert self.toolEvent.targetId == 42
        assert self.toolEvent.targetClassUuid == "target-tool-uuid-1234"
        assert self.toolEvent.eventType == "toolEvent"
        assert self.toolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolEvent(readOnly=False)
        assert defaultEvt.targetToolId == 0
        assert defaultEvt.targetToolType == ""
        assert defaultEvt.targetToolName == ""
        assert defaultEvt.targetToolVersion == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "toolEvent"
        assert defaultEvt.event == "tool event"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolEvent(targetToolVersion=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.toolEvent.targetToolId = 200
        assert self.toolEvent.targetToolId == 200
        with self.assertRaises(TypeError):
            self.toolEvent.targetToolId = "bad"

        self.toolEvent.targetToolType = "error"
        assert self.toolEvent.targetToolType == "error"
        with self.assertRaises(TypeError):
            self.toolEvent.targetToolType = 123

        self.toolEvent.targetToolName = "system error"
        assert self.toolEvent.targetToolName == "system error"
        with self.assertRaises(TypeError):
            self.toolEvent.targetToolName = 123

        self.toolEvent.targetToolVersion = "5.0.0"
        assert self.toolEvent.targetToolVersion == "5.0.0"
        with self.assertRaises(TypeError):
            self.toolEvent.targetToolVersion = 123

        self.toolEvent.lock()
        for attr, val in [("targetToolId", 1), ("targetToolType", "x"), ("targetToolName", "x"), ("targetToolVersion", "1.0.0")]:
            with self.assertRaises(PermissionError):
                setattr(self.toolEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolEvent.to_dict()
        createdEvt = ToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, ToolEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.toolEvent.uuid
        assert createdEvt.targetToolId == 100
        assert createdEvt.targetClassUuid == "target-tool-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            ToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolEvent.__init_from_dict__({"targetToolId": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = ToolEvent.__init_from_json__(self.toolEvent.to_json())
        assert isinstance(createdEvt, ToolEvent)
        assert createdEvt.uuid == self.toolEvent.uuid
        assert createdEvt.targetToolId == 100
        with self.assertRaises(TypeError):
            ToolEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = ToolEvent.__init_from_bytes__(self.toolEvent.to_bytes())
        assert isinstance(createdEvt, ToolEvent)
        assert createdEvt.uuid == self.toolEvent.uuid
        assert createdEvt.targetToolId == 100
        with self.assertRaises(TypeError):
            ToolEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceTool = Tool(id=55, className="CustomTool", classId=12, classCode=0x120, toolId=77, toolType="customTool", toolName="custom scanner", toolVersion="2.0.2", readOnly=False)
        assert self.toolEvent.set_target_from_instance(sourceTool) == True
        assert self.toolEvent.targetId == 55
        assert self.toolEvent.targetClassUuid == sourceTool.uuid
        assert self.toolEvent.targetToolId == 77
        assert self.toolEvent.targetToolType == "customTool"
        assert self.toolEvent.targetToolName == "custom scanner"
        assert self.toolEvent.targetToolVersion == "2.0.2"

        assert self.toolEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.toolEvent.set_target_from_instance("not_an_instance") == False
        assert self.toolEvent.targetId == 55
        assert self.toolEvent.targetToolId == 77

        self.toolEvent.lock()
        assert self.toolEvent.set_target_from_instance(sourceTool) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.toolEvent.check_targetToolId_conformity() == True
        assert self.toolEvent.check_targetToolType_conformity() == True
        assert self.toolEvent.check_targetToolName_conformity() == True
        assert self.toolEvent.check_targetToolVersion_conformity() == True
        assert self.toolEvent.check_attributes_conformity() == True

        sourceTool = Tool(id=55, className="CustomTool", classId=12, classCode=0x120, toolId=77, toolType="customTool", toolName="custom scanner", toolVersion="2.0.2", readOnly=False)
        assert self.toolEvent.set_target_from_tool(sourceTool) == True
        assert self.toolEvent.targetId == 55
        assert self.toolEvent.targetClassUuid == sourceTool.uuid
        assert self.toolEvent.targetClassName == "CustomTool"
        assert self.toolEvent.targetToolId == 77
        assert self.toolEvent.targetToolType == "customTool"
        assert self.toolEvent.targetToolName == "custom scanner"
        assert self.toolEvent.targetToolVersion == "2.0.2"
        assert self.toolEvent.set_target_from_tool("not_a_tool") == False

        assert self.toolEvent.update({"targetToolId": 88, "targetToolType": "t2", "targetToolName": "n2", "targetToolVersion": "2.0.4"}) == True
        assert self.toolEvent.targetToolId == 88
        assert self.toolEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.toolEvent.subEvent == "parentUpdated"

        exported = self.toolEvent.to_dict()
        rebuilt = ToolEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.toolEvent
        assert rebuilt.from_dict({"targetToolId": 1, "targetToolType": "t", "targetToolName": "n", "targetToolVersion": "1.0.0"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetToolId: 88" in str(self.toolEvent)
        self.toolEvent._targetToolId = "invalid"
        assert self.toolEvent.check_targetToolId_conformity() == False
        assert self.toolEvent.check_attributes_conformity() == False
        assert str(self.toolEvent) == "class not conform"