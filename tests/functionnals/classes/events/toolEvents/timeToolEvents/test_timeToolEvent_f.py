"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.timeToolEvents.timeToolEvent import *

class Test_timeToolEvent_f(unittest.TestCase):
    """
        functional testing class of the TimeToolEvent

            test scenarios:
                1. TimeToolEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (TimeToolEvent, ToolEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "timeValue": "2026-12-26T14:30:00",
            "timeAction": "convert",
            "targetToolId": 100,
            "targetToolType": "timeTool",
            "targetToolName": "time manager",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "target-time-tool-event-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "timeToolEvent",
            "event": "Time tool event on 2026-12-26T14:30:00",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "TimeToolEvent",
            "description": "Time tool event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "TimeToolEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Time tool event class",
            "tags": ["timeTool", "convert", "time"],
            "sourceName": "time_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_time_tool_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = TimeToolEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.timeValue == "2026-12-26T14:30:00"
            assert evt.timeAction == "convert"

            targetInstance = TimeTool(id=310, readOnly=False, className="TimeTool", classId=22, classCode=0x220, toolId=505, toolType="timeTool", toolName="time manager ready", toolVersion="2.0.2")
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "timeTool"
            assert evt.targetToolName == "time manager ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"timeValue": "2026-12-27T08:00:00", "processed": True}) == True
            assert evt.timeValue == "2026-12-27T08:00:00"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"timeValue": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.timeValue = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = TimeToolEvent(**self.baseData)

        try:
            raise evt
        except TimeToolEvent as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.timeAction == "convert"
            assert "timeAction: convert" in str(caughtEvent)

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
        sourceEvt = TimeToolEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = TimeToolEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = TimeToolEvent.__init_from_json__(exportedJson)
        fromBytesEvt = TimeToolEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, TimeToolEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.timeValue == sourceEvt.timeValue
            assert reconstructed.timeAction == "convert"

        targetEvt = TimeToolEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = TimeToolEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = TimeToolEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["timeValue"] = "1999-01-01T00:00:00"
        tamperedEvt = TimeToolEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = TimeToolEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.timeValue = "2026-12-28T09:15:00"
            differences = original.diff(cloneEvt)
            assert differences["timeValue"] == {"old": "2026-12-26T14:30:00", "new": "2026-12-28T09:15:00"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return TimeToolEvent(
            timeValue="_identity",
            timeAction="_identity",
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
            eventType="timeToolEvent_identity",
            event="time tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="TimeToolEvent_identity",
            description="instance of time tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="TimeToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a time tool event_identity",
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
                received = TimeToolEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = TimeToolEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = TimeToolEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
