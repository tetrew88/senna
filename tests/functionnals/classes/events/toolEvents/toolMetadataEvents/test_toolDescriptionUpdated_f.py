"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolDescriptionUpdated import *

class Test_toolDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the ToolDescriptionUpdated

            test scenarios:
                1. ToolDescriptionUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ToolDescriptionUpdated, ToolMetadataEvent, ClassEvent, ToolEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2801,
            "metadataField": "description",
            "modifiedKeys": [],
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "desc-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 29001,
            "eventType": "toolMetadataEvent",
            "event": "Sensor node description updated",
            "subEvent": "descriptionEdited",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolDescriptionUpdated",
            "description": "Tool description update notification event",
            "extraData": {"author": "operator_1"},
            "classId": 52,
            "classLevel": 1,
            "classCode": 0x323,
            "className": "ToolDescriptionUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool description updated event class",
            "tags": ["tool", "description", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_description_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolDescriptionUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "description"
            assert evt.targetId == 42

            targetInstance = Tool(id=195, readOnly=False, className="SystemTool", classId=22, classCode=0x220, toolId=505, toolType="systemTool", toolName="system scanner ready", toolVersion="2.0.2")
            targetInstance.description = "Main living room thermostat"
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "systemTool"
            assert evt.targetToolName == "system scanner ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 195
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "descriptionValidated", "processed": True}) == True
            assert evt.subEvent == "descriptionValidated"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ToolDescriptionUpdated(**self.baseData)

        try:
            raise evt
        except ToolDescriptionUpdated as caughtEvent:
            assert caughtEvent.id == 2801
            assert caughtEvent.metadataField == "description"
            assert "metadataField: description" in str(caughtEvent)

        with self.assertRaises(ToolMetadataEvent):
            raise evt
        with self.assertRaises(ClassMetadataEvent):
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
        sourceEvt = ToolDescriptionUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolDescriptionUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolDescriptionUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ToolDescriptionUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolDescriptionUpdated)
            assert isinstance(reconstructed, ToolMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "description"
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ToolDescriptionUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolDescriptionUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolDescriptionUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["description"] = "Tampered description"
        tamperedEvt = ToolDescriptionUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolDescriptionUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.description = "Updated description text"
            differences = original.diff(cloneEvt)
            assert differences["description"] == {
                "old": "Tool description update notification event",
                "new": "Updated description text"
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            eventType="toolMetadataEvent_identity",
            event="tool description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolDescriptionUpdated_identity",
            description="instance of tool description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool description updated event_identity",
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
                received = ToolDescriptionUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolDescriptionUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolDescriptionUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
