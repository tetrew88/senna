"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolEvent import *

class Test_toolEvent_f(unittest.TestCase):
    """
        functional testing class of the ToolEvent

            test scenarios:
                1. ToolEvent lifecycle & target tool binding via set_target_from_tool()
                2. Exception raising & multiple inheritance catching behavior (ToolEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetToolId": 100,
            "targetToolType": "sensorTool",
            "targetToolName": "class sensor",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "tool-event-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "toolEvent",
            "event": "Meta event tracking class sensor",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolEvent",
            "description": "Tool event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "ToolEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool event class",
            "tags": ["tool", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetToolId == 100

            targetEvt = Tool(id=77, className="SystemTool", classId=30, classCode=0x300, toolId=505, toolType="systemTool", toolName="system scanner", toolVersion="2.0.0", readOnly=False)
            assert evt.set_target_from_tool(targetEvt) == True
            assert evt.targetId == 77
            assert evt.targetClassUuid == targetEvt.uuid
            assert evt.targetClassName == "SystemTool"
            assert evt.targetToolId == 505
            assert evt.targetToolType == "systemTool"
            assert evt.targetToolName == "system scanner"
            assert evt.targetToolVersion == "2.0.0"

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetToolName": "system scanner ready", "processed": True}) == True
            assert evt.targetToolName == "system scanner ready"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_tool(targetEvt) == False
        assert evt.update({"targetToolName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetToolName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = ToolEvent(**self.baseData)

        try:
            raise evt
        except ToolEvent as caughtEvt:
            assert caughtEvt.id == 2001
            assert caughtEvt.targetToolId == 100
            assert "targetToolId: 100" in str(caughtEvt)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ToolEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ToolEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetToolId == 100
            assert reconstructed.targetClassUuid == "tool-event-target-uuid-1234"

        targetEvt = ToolEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetToolId"] = 999
        tamperedEvt = ToolEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetToolName = "class sensor updated"
            differences = original.diff(cloneEvt)
            assert differences["targetToolName"] == {"old": "class sensor", "new": "class sensor updated"}