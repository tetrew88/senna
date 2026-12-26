"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventIdentityUpdated import *

class Test_eventIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the EventIdentityUpdated

            test scenarios:
                1. EventIdentityUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventIdentityUpdated, EventMetadataEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3601,
            "metadataField": "identity",
            "modifiedKeys": ["className", "classId", "classCode"],
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "identity-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 37001,
            "eventType": "eventMetadataEvent",
            "event": "Sensor node identity updated",
            "subEvent": "identityReassigned",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "EventIdentityUpdated",
            "description": "Event identity update notification event",
            "extraData": {"reason": "migration"},
            "classId": 60,
            "classLevel": 1,
            "classCode": 0x331,
            "className": "EventIdentityUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event identity updated event class",
            "tags": ["event", "identity", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_event_identity_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventIdentityUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "identity"
            assert evt.modifiedKeys == ["className", "classId", "classCode"]
            assert evt.targetId == 42

            targetInstance = Event(id=240, readOnly=False, className="SmartThermostat", classId=25, classCode=0x250, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 240
            assert evt.targetClassName == "SmartThermostat"
            assert evt.targetClassId == 25
            assert evt.targetClassCode == 0x250

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"modifiedKeys": ["classLevel", "instanceVersion"], "processed": True}) == True
            assert evt.modifiedKeys == ["classLevel", "instanceVersion"]
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"modifiedKeys": ["forged"]}) == False
        with self.assertRaises(PermissionError):
            evt.modifiedKeys = ["forged"]

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventIdentityUpdated(**self.baseData)

        try:
            raise evt
        except EventIdentityUpdated as caughtEvent:
            assert caughtEvent.id == 3601
            assert caughtEvent.metadataField == "identity"
            assert "metadataField: identity" in str(caughtEvent)

        with self.assertRaises(EventMetadataEvent):
            raise evt
        with self.assertRaises(ClassMetadataEvent):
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
        sourceEvt = EventIdentityUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventIdentityUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = EventIdentityUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = EventIdentityUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventIdentityUpdated)
            assert isinstance(reconstructed, EventMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "identity"
            assert reconstructed.modifiedKeys == sourceEvt.modifiedKeys

        targetEvt = EventIdentityUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventIdentityUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventIdentityUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["modifiedKeys"] = ["tamperedIdentityKey"]
        tamperedEvt = EventIdentityUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventIdentityUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.modifiedKeys = ["classType"]
            differences = original.diff(cloneEvt)
            assert differences["modifiedKeys"] == {
                "old": ["className", "classId", "classCode"],
                "new": ["classType"]
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            eventType="eventMetadataEvent_identity",
            event="event identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventIdentityUpdated_identity",
            description="instance of event identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event identity updated event_identity",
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
                received = EventIdentityUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventIdentityUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventIdentityUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
