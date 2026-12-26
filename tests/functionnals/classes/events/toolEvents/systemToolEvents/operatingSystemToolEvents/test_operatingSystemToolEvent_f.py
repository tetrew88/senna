"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.operatingSystemToolEvents.operatingSystemToolEvent import *

class Test_operatingSystemToolEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemToolEvent

            test scenarios:
                1. OperatingSystemToolEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (OperatingSystemToolEvent, ToolEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "operatingSystemValue": "release",
            "operatingSystemAction": "read",
            "targetToolId": 100,
            "targetToolType": "operatingSystemTool",
            "targetToolName": "os manager",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "target-time-tool-event-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "operatingSystemToolEvent",
            "event": "Operating system tool event on release",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "OperatingSystemToolEvent",
            "description": "Operating system tool event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "OperatingSystemToolEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Operating system tool event class",
            "tags": ["operatingSystemTool", "read", "time"],
            "sourceName": "time_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_time_tool_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = OperatingSystemToolEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.operatingSystemValue == "release"
            assert evt.operatingSystemAction == "read"

            targetInstance = OperatingSystemTool(id=310, readOnly=False, className="OperatingSystemTool", classId=22, classCode=0x220, toolId=505, toolType="operatingSystemTool", toolName="os manager ready", toolVersion="2.0.2")
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "operatingSystemTool"
            assert evt.targetToolName == "os manager ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"operatingSystemValue": "2026-12-27T08:00:00", "processed": True}) == True
            assert evt.operatingSystemValue == "2026-12-27T08:00:00"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"operatingSystemValue": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.operatingSystemValue = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = OperatingSystemToolEvent(**self.baseData)

        try:
            raise evt
        except OperatingSystemToolEvent as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.operatingSystemAction == "read"
            assert "operatingSystemAction: read" in str(caughtEvent)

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
        sourceEvt = OperatingSystemToolEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = OperatingSystemToolEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = OperatingSystemToolEvent.__init_from_json__(exportedJson)
        fromBytesEvt = OperatingSystemToolEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, OperatingSystemToolEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.operatingSystemValue == sourceEvt.operatingSystemValue
            assert reconstructed.operatingSystemAction == "read"

        targetEvt = OperatingSystemToolEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = OperatingSystemToolEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = OperatingSystemToolEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["operatingSystemValue"] = "1999-01-01T00:00:00"
        tamperedEvt = OperatingSystemToolEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = OperatingSystemToolEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.operatingSystemValue = "2026-12-28T09:15:00"
            differences = original.diff(cloneEvt)
            assert differences["operatingSystemValue"] == {"old": "release", "new": "2026-12-28T09:15:00"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return OperatingSystemToolEvent(
            operatingSystemValue="_identity",
            operatingSystemAction="_identity",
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
            eventType="operatingSystemToolEvent_identity",
            event="operating system tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="OperatingSystemToolEvent_identity",
            description="instance of operating system tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="OperatingSystemToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an operating system tool event_identity",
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
                received = OperatingSystemToolEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = OperatingSystemToolEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = OperatingSystemToolEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
