"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventIgnored import *

class Test_eventIgnored_f(unittest.TestCase):
    """
        functional testing class of the EventIgnored

            test scenarios:
                1. EventIgnored lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventIgnored, EventRoutingEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 12401,
            "busName": "core_bus",
            "handlerName": "alert_handler",
            "routingAction": "ignore",
            "routingReason": "already_known",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "ignored-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 125001,
            "eventType": "eventRoutingEvent",
            "event": "Sensor event ignored by alert_handler",
            "subEvent": "handlerSkipped",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventIgnored",
            "description": "Event ignored notification",
            "extraData": {"channel": "sensors"},
            "classId": 155,
            "classLevel": 1,
            "classCode": 0x605,
            "className": "EventIgnored",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event ignored event class",
            "tags": ["event", "routing", "ignored"],
            "sourceName": "core_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_ignored_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventIgnored(**self.baseData)
            assert evt.isConform == True
            assert evt.busName == "core_bus"
            assert evt.handlerName == "alert_handler"
            assert evt.routingAction == "ignore"
            assert evt.routingReason == "already_known"

            targetInstance = Event(id=905, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 905
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"busName": "backup_bus", "processed": True}) == True
            assert evt.busName == "backup_bus"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"busName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.busName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventIgnored(**self.baseData)

        try:
            raise evt
        except EventIgnored as caughtEvent:
            assert caughtEvent.id == 12401
            assert caughtEvent.routingAction == "ignore"
            assert "routingAction: ignore" in str(caughtEvent)

        with self.assertRaises(EventRoutingEvent):
            raise evt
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
        sourceEvt = EventIgnored(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventIgnored.__init_from_dict__(exportedDict)
        fromJsonEvt = EventIgnored.__init_from_json__(exportedJson)
        fromBytesEvt = EventIgnored.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventIgnored)
            assert isinstance(reconstructed, EventRoutingEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.busName == sourceEvt.busName
            assert reconstructed.handlerName == sourceEvt.handlerName
            assert reconstructed.routingAction == "ignore"
            assert reconstructed.routingReason == "already_known"

        targetEvt = EventIgnored(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventIgnored(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventIgnored(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["busName"] = "rogue_bus"
        tamperedEvt = EventIgnored(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventIgnored(**self.baseData)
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
            differences = original.diff(cloneEvt)
            assert differences["busName"] == {"old": "core_bus", "new": "archive_bus"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventIgnored(
            busName="_identity",
            handlerName="_identity",
            routingAction="ignore_identity",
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
            event="event ignored_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventIgnored_identity",
            description="instance of event ignored event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventIgnored_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event ignored event_identity",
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
                received = EventIgnored.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventIgnored.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventIgnored(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
