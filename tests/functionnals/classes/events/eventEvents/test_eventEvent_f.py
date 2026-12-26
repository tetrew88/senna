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
                2. Exception raising & multiple inheritance catching behavior (EventEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetEventId": 100,
            "targetEventType": "classLifeCycleEvent",
            "targetEventName": "class created",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "event-event-target-uuid-1234",
            "targetClassName": "ClassCreated",
            "targetClassId": 15,
            "targetClassCode": 0x150,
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

            targetEvt = Event(id=77, className="SystemEvent", classId=30, classCode=0x300, eventId=505, eventType="systemEvent", event="system boot", eventCode=200, readOnly=False)
            assert evt.set_target_from_event(targetEvt) == True
            assert evt.targetId == 77
            assert evt.targetClassUuid == targetEvt.uuid
            assert evt.targetClassName == "SystemEvent"
            assert evt.targetEventId == 505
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

        with self.assertRaises(ClassEvent):
            raise evt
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
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetEventId == 100
            assert reconstructed.targetClassUuid == "event-event-target-uuid-1234"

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