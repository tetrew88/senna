"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventEvent import *

class Test_eventEvent_f(unittest.TestCase):
    """
        functional testing class of the EventEvent

            test scenarios:
                1. EventEvent lifecycle & target event binding via set_target_from_event()
                2. Exception raising & inheritance catching behavior (EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetEventId": 100,
            "targetEventUuid": "event-event-target-uuid-1234",
            "targetEventType": "classLifeCycleEvent",
            "targetEventName": "class created",
            "targetEventCode": 201,
            "eventId": 20001,
            "eventType": "eventEvent",
            "event": "Meta event tracking class created",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventEvent",
            "description": "Event event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "EventEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event event class",
            "tags": ["event", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetEventId == 100

            targetEvt = Event(eventId=505, eventType="systemEvent", event="system boot", eventCode=200, readOnly=False)
            assert evt.set_target_from_event(targetEvt) == True
            assert evt.targetEventId == 505
            assert evt.targetEventUuid == targetEvt.uuid
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system boot"
            assert evt.targetEventCode == 200

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetEventName": "system ready", "processed": True}) == True
            assert evt.targetEventName == "system ready"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_event(targetEvt) == False
        assert evt.update({"targetEventName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetEventName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = EventEvent(**self.baseData)

        try:
            raise evt
        except EventEvent as caughtEvt:
            assert caughtEvt.id == 2001
            assert caughtEvt.targetEventId == 100
            assert "targetEventId: 100" in str(caughtEvt)

        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = EventEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = EventEvent.__init_from_json__(exportedJson)
        fromBytesEvt = EventEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetEventId == 100
            assert reconstructed.targetEventUuid == "event-event-target-uuid-1234"

        targetEvt = EventEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetEventId"] = 999
        tamperedEvt = EventEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetEventName = "class updated"
            differences = original.diff(cloneEvt)
            assert differences["targetEventName"] == {"old": "class created", "new": "class updated"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventEvent(
            targetEventId=1,
            targetEventUuid="_identity",
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            eventId=1,
            eventType="eventEvent_identity",
            event="event event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventEvent_identity",
            description="instance of event event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event event of the core_identity",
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
                received = EventEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
