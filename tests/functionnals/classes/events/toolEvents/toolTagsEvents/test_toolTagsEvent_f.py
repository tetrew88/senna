"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *

class Test_toolTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the ToolTagsEvent

            test scenarios:
                1. ToolTagsEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ToolTagsEvent, ClassEvent, ToolEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1701,
            "tagAction": "added",
            "targetTag": "production_ready",
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "tags-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 18001,
            "eventType": "toolTagsEvent",
            "event": "Tag added to sensor node",
            "subEvent": "tagAdded",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolTagsEvent",
            "description": "Tool tags modification notification event",
            "extraData": {"totalTags": 3},
            "classId": 41,
            "classLevel": 1,
            "classCode": 0x312,
            "className": "ToolTagsEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool tags event class",
            "tags": ["tool", "tags", "metadata"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_tags_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolTagsEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1701
            assert evt.tagAction == "added"
            assert evt.targetTag == "production_ready"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'ajout de tag sur une instance Tool réelle
            taggedInstance = Tool(
                id=140,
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
            assert evt.targetId == 140
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "SystemTool"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Mise à jour vers une suppression de tag
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "tagAction": "removed",
                "targetTag": "calibrated",
                "subEvent": "tagRemoved",
                "processed": True
            }) == True
            assert evt.tagAction == "removed"
            assert evt.targetTag == "calibrated"
            assert evt.subEvent == "tagRemoved"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(taggedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"tagAction": "updated"}) == False

        with self.assertRaises(PermissionError):
            evt.tagAction = "updated"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ToolTagsEvent(**self.baseData)

        try:
            raise evt
        except ToolTagsEvent as caughtEvent:
            assert caughtEvent.id == 1701
            assert caughtEvent.tagAction == "added"
            assert caughtEvent.targetTag == "production_ready"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag added to sensor node"
            assert caughtEvent.args == ("Tag added to sensor node",)
            assert "tagAction: added" in str(caughtEvent)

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
        sourceEvt = ToolTagsEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolTagsEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolTagsEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ToolTagsEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolTagsEvent)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.eventType == "toolTagsEvent"

        targetEvt = ToolTagsEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolTagsEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolTagsEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["tagAction"] = "removed"
        tamperedEvt = ToolTagsEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolTagsEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.tagAction == original.tagAction
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.tagAction = "removed"
            cloneEvt.targetTag = "deprecated"

            differences = original.diff(cloneEvt)
            assert "tagAction" in differences
            assert differences["tagAction"] == {"old": "added", "new": "removed"}
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "production_ready", "new": "deprecated"}


    """identity scenarios"""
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


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ToolTagsEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolTagsEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolTagsEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
