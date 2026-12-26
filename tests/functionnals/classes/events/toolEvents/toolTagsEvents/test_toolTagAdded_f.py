"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagAdded import *

class Test_toolTagAdded_f(unittest.TestCase):
    """
        functional testing class of the ToolTagAdded

            test scenarios:
                1. ToolTagAdded lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ToolTagAdded, ToolTagsEvent, ClassEvent, ToolEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1801,
            "targetTag": "production_ready",
            "tagAction": "added",
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "tag-added-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 19001,
            "eventType": "toolTagAdded",
            "event": "Tag added to sensor node",
            "subEvent": "tagAdded",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolTagAdded",
            "description": "Tool tag addition notification event",
            "extraData": {"totalTags": 3},
            "classId": 42,
            "classLevel": 1,
            "classCode": 0x313,
            "className": "ToolTagAdded",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool tag added event class",
            "tags": ["tool", "tag", "added"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_tag_added_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolTagAdded(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1801
            assert evt.tagAction == "added"
            assert evt.targetTag == "production_ready"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'ajout réel de tag sur une instance Tool
            taggedInstance = Tool(
                id=145,
                readOnly=False,
                className="SystemTool",
                classId=22,
                classCode=0x220,
                toolId=505,
                toolType="systemTool",
                toolName="system scanner ready",
                toolVersion="2.0.2"
            )
            taggedInstance.add_tag("calibrated")

            assert evt.set_target_from_instance(taggedInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "systemTool"
            assert evt.targetToolName == "system scanner ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 145
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "SystemTool"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetTag": "calibrated",
                "subEvent": "thermostatTagAdded",
                "processed": True
            }) == True
            assert evt.targetTag == "calibrated"
            assert evt.subEvent == "thermostatTagAdded"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(taggedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetTag": "forged_tag"}) == False

        with self.assertRaises(PermissionError):
            evt.targetTag = "forged_tag"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ToolTagAdded(**self.baseData)

        try:
            raise evt
        except ToolTagAdded as caughtEvent:
            assert caughtEvent.id == 1801
            assert caughtEvent.tagAction == "added"
            assert caughtEvent.targetTag == "production_ready"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag added to sensor node"
            assert caughtEvent.args == ("Tag added to sensor node",)
            assert "targetTag: production_ready" in str(caughtEvent)

        with self.assertRaises(ToolTagsEvent):
            raise evt

        with self.assertRaises(ClassTagsEvent):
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
        sourceEvt = ToolTagAdded(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolTagAdded.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolTagAdded.__init_from_json__(exportedJson)
        fromBytesEvt = ToolTagAdded.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolTagAdded)
            assert isinstance(reconstructed, ToolTagsEvent)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.eventType == "toolTagAdded"

        targetEvt = ToolTagAdded(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolTagAdded(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolTagAdded(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = ToolTagAdded(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolTagAdded(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.targetTag == original.targetTag
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTag = "verified_sensor"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "production_ready", "new": "verified_sensor"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="tool tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTagAdded_identity",
            description="instance of tool tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool tag added event_identity",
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
                received = ToolTagAdded.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolTagAdded.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolTagAdded(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
