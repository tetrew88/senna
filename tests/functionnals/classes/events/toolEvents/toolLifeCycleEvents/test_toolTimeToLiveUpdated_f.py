"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveUpdated import *

class Test_toolTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the ToolTimeToLiveUpdated

            test scenarios:
                1. ToolTimeToLiveUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ToolTimeToLiveUpdated, ToolLifeCycleEvent, ClassEvent, ToolEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4501,
            "oldTimeToLive": 60,
            "newTimeToLive": 600,
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "ttl-updated-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 46001,
            "eventType": "toolLifeCycleEvent",
            "event": "Sensor node timeToLive updated",
            "subEvent": "ttlExtended",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolTimeToLiveUpdated",
            "description": "Tool TTL modification notification event",
            "extraData": {"policy": "extended_retention"},
            "classId": 69,
            "classLevel": 1,
            "classCode": 0x340,
            "className": "ToolTimeToLiveUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool time to live updated event class",
            "tags": ["tool", "ttl", "updated", "lifecycle"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_ttl_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolTimeToLiveUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.oldTimeToLive == 60
            assert evt.newTimeToLive == 600

            targetInstance = Tool(id=330, readOnly=False, className="SystemTool", classId=22, classCode=0x220, toolId=505, toolType="systemTool", toolName="system scanner ready", toolVersion="2.0.2", timeToLive=120)
            oldTtl = targetInstance.timeToLive
            targetInstance.timeToLive = 900
            newTtl = targetInstance.timeToLive

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "systemTool"
            assert evt.targetToolName == "system scanner ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.update({"oldTimeToLive": oldTtl, "newTimeToLive": newTtl}) == True
            assert evt.targetId == 330
            assert evt.oldTimeToLive == 120
            assert evt.newTimeToLive == 900

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newTimeToLive": 0}) == False
        with self.assertRaises(PermissionError):
            evt.newTimeToLive = 0

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ToolTimeToLiveUpdated(**self.baseData)

        try:
            raise evt
        except ToolTimeToLiveUpdated as caughtEvent:
            assert caughtEvent.id == 4501
            assert caughtEvent.newTimeToLive == 600
            assert "newTimeToLive: 600" in str(caughtEvent)

        with self.assertRaises(ToolLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassLifeCycleEvent):
            raise evt
        with self.assertRaises(ToolEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ToolTimeToLiveUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolTimeToLiveUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolTimeToLiveUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ToolTimeToLiveUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolTimeToLiveUpdated)
            assert isinstance(reconstructed, ToolLifeCycleEvent)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.oldTimeToLive == sourceEvt.oldTimeToLive
            assert reconstructed.newTimeToLive == sourceEvt.newTimeToLive

        targetEvt = ToolTimeToLiveUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolTimeToLiveUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolTimeToLiveUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newTimeToLive"] = 0
        tamperedEvt = ToolTimeToLiveUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolTimeToLiveUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newTimeToLive = 1200
            differences = original.diff(cloneEvt)
            assert differences["newTimeToLive"] == {"old": 600, "new": 1200}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="toolLifeCycleEvent_identity",
            event="tool time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTimeToLiveUpdated_identity",
            description="instance of tool time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool time to live updated event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ToolTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolTimeToLiveUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolTimeToLiveUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
