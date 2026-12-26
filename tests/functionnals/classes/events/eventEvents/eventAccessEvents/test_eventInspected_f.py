"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventInspected import *

class Test_eventInspected_f(unittest.TestCase):
    """
        functional testing class of the EventInspected

            test scenarios:
                1. EventInspected lifecycle & target event binding via set_target_from_event()
                2. Exception raising & inheritance catching behavior (EventInspected, EventAccessEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2201,
            "accessorName": "audit_service",
            "accessType": "inspect",
            "targetEventId": 100,
            "targetEventUuid": "event-inspected-target-uuid-1234",
            "targetEventType": "classLifeCycleEvent",
            "targetEventName": "class created",
            "targetEventCode": 201,
            "eventId": 22001,
            "eventType": "eventAccessEvent",
            "event": "Audit service inspected class created event",
            "subEvent": "eventInspectionCompleted",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventInspected",
            "description": "Event inspected notification",
            "extraData": {"auditor": "compliance_worker"},
            "classId": 202,
            "classLevel": 1,
            "classCode": 0x602,
            "className": "EventInspected",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event inspected class",
            "tags": ["event", "inspected", "audit"],
            "sourceName": "audit_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_inspected_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventInspected(**self.baseData)
            assert evt.isConform == True
            assert evt.accessorName == "audit_service"
            assert evt.accessType == "inspect"

            targetEvt = Event(eventId=520, eventType="systemEvent", event="system boot", eventCode=200, readOnly=False)
            assert evt.set_target_from_event(targetEvt) == True
            assert evt.targetEventId == 520
            assert evt.targetEventUuid == targetEvt.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"accessorName": "telemetry_inspector", "processed": True}) == True
            assert evt.accessorName == "telemetry_inspector"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_event(targetEvt) == False
        assert evt.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.accessorName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = EventInspected(**self.baseData)

        try:
            raise evt
        except EventInspected as caughtEvt:
            assert caughtEvt.id == 2201
            assert caughtEvt.accessorName == "audit_service"
            assert "accessorName: audit_service" in str(caughtEvt)

        with self.assertRaises(EventAccessEvent):
            raise evt
        with self.assertRaises(EventEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = EventInspected(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventInspected.__init_from_dict__(exportedDict)
        fromJsonEvt = EventInspected.__init_from_json__(exportedJson)
        fromBytesEvt = EventInspected.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventInspected)
            assert isinstance(reconstructed, EventAccessEvent)
            assert isinstance(reconstructed, EventEvent)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "audit_service"

        targetEvt = EventInspected(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventInspected(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventInspected(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_accessor"
        tamperedEvt = EventInspected(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventInspected(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.accessorName = "security_auditor"
            differences = original.diff(cloneEvt)
            assert differences["accessorName"] == {"old": "audit_service", "new": "security_auditor"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventInspected(
            accessorName="_identity",
            accessType="inspect_identity",
            targetEventId=1,
            targetEventUuid="_identity",
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            eventId=1,
            eventType="eventAccessEvent_identity",
            event="event inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventInspected_identity",
            description="instance of event inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event inspected event_identity",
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
                received = EventInspected.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventInspected.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventInspected(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
