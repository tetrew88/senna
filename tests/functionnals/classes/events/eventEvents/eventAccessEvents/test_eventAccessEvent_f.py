"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *

class Test_eventAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the EventAccessEvent

            test scenarios:
                1. EventAccessEvent lifecycle & target event binding via set_target_from_event()
                2. Exception raising & inheritance catching behavior (EventAccessEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2101,
            "accessorName": "audit_service",
            "accessType": "inspect",
            "targetEventId": 100,
            "targetEventUuid": "event-access-target-uuid-1234",
            "targetEventType": "classLifeCycleEvent",
            "targetEventName": "class created",
            "targetEventCode": 201,
            "eventId": 21001,
            "eventType": "eventAccessEvent",
            "event": "Audit service inspected class created event",
            "subEvent": "eventAccessLogged",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventAccessEvent",
            "description": "Event access event notification",
            "extraData": {"auditor": "compliance_worker"},
            "classId": 201,
            "classLevel": 1,
            "classCode": 0x601,
            "className": "EventAccessEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event access event class",
            "tags": ["event", "access", "audit"],
            "sourceName": "audit_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_access_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventAccessEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.accessorName == "audit_service"
            assert evt.accessType == "inspect"

            targetEvt = Event(eventId=510, eventType="systemEvent", event="system boot", eventCode=200, readOnly=False)
            assert evt.set_target_from_event(targetEvt) == True
            assert evt.targetEventId == 510
            assert evt.targetEventUuid == targetEvt.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"accessorName": "checksum_verifier", "accessType": "verify", "processed": True}) == True
            assert evt.accessorName == "checksum_verifier"
            assert evt.accessType == "verify"

        assert evt.lock() == True
        assert evt.set_target_from_event(targetEvt) == False
        assert evt.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.accessorName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = EventAccessEvent(**self.baseData)

        try:
            raise evt
        except EventAccessEvent as caughtEvt:
            assert caughtEvt.id == 2101
            assert caughtEvt.accessorName == "audit_service"
            assert "accessorName: audit_service" in str(caughtEvt)

        with self.assertRaises(EventEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = EventAccessEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventAccessEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = EventAccessEvent.__init_from_json__(exportedJson)
        fromBytesEvt = EventAccessEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventAccessEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "audit_service"

        targetEvt = EventAccessEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventAccessEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventAccessEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_accessor"
        tamperedEvt = EventAccessEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventAccessEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.accessType = "read"
            differences = original.diff(cloneEvt)
            assert differences["accessType"] == {"old": "inspect", "new": "read"}