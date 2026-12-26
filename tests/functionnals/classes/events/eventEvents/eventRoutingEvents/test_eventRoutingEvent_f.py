"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import *

class Test_eventRoutingEvent_f(unittest.TestCase):
    """
        functional testing class of the EventRoutingEvent

            test scenarios:
                1. EventRoutingEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventRoutingEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 12001,
            "busName": "core_bus",
            "handlerName": "alert_handler",
            "routingAction": "route",
            "routingReason": "subscribed_type",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "routing-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 121001,
            "eventType": "eventRoutingEvent",
            "event": "Sensor event routed on core_bus",
            "subEvent": "routingTraced",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventRoutingEvent",
            "description": "Event routing event notification",
            "extraData": {"channel": "sensors"},
            "classId": 151,
            "classLevel": 1,
            "classCode": 0x601,
            "className": "EventRoutingEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event routing event class",
            "tags": ["event", "routing"],
            "sourceName": "core_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_routing_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventRoutingEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.busName == "core_bus"
            assert evt.handlerName == "alert_handler"
            assert evt.routingAction == "route"
            assert evt.routingReason == "subscribed_type"
            assert evt.targetId == 42

            targetInstance = Event(id=901, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 901
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"busName": "redis_bus", "handlerName": "audit_handler", "routingAction": "dispatch", "routingReason": "manual_choice", "processed": True}) == True
            assert evt.busName == "redis_bus"
            assert evt.handlerName == "audit_handler"
            assert evt.routingAction == "dispatch"
            assert evt.routingReason == "manual_choice"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"busName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.busName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventRoutingEvent(**self.baseData)

        try:
            raise evt
        except EventRoutingEvent as caughtEvent:
            assert caughtEvent.id == 12001
            assert caughtEvent.busName == "core_bus"
            assert "busName: core_bus" in str(caughtEvent)

        with self.assertRaises(EventEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = EventRoutingEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventRoutingEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = EventRoutingEvent.__init_from_json__(exportedJson)
        fromBytesEvt = EventRoutingEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventRoutingEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.busName == sourceEvt.busName
            assert reconstructed.handlerName == sourceEvt.handlerName
            assert reconstructed.routingAction == sourceEvt.routingAction
            assert reconstructed.routingReason == sourceEvt.routingReason

        targetEvt = EventRoutingEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventRoutingEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventRoutingEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["routingAction"] = "filter"
        tamperedEvt = EventRoutingEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventRoutingEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.busName = "archive_bus"
            cloneEvt.handlerName = "audit_handler"
            cloneEvt.routingAction = "dispatch"
            cloneEvt.routingReason = "manual_choice"
            differences = original.diff(cloneEvt)
            assert differences["busName"] == {"old": "core_bus", "new": "archive_bus"}
            assert differences["handlerName"] == {"old": "alert_handler", "new": "audit_handler"}
            assert differences["routingAction"] == {"old": "route", "new": "dispatch"}
            assert differences["routingReason"] == {"old": "subscribed_type", "new": "manual_choice"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventRoutingEvent(
            busName="_identity",
            handlerName="_identity",
            routingAction="_identity",
            routingReason="_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventRoutingEvent_identity",
            event="event routing event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventRoutingEvent_identity",
            description="instance of event routing event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventRoutingEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event routing event_identity",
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
                received = EventRoutingEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventRoutingEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventRoutingEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
