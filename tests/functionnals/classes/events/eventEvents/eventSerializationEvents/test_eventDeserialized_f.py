"""extra import"""
import json
import unittest

"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventDeserialized import *


class Test_eventDeserialized_f(unittest.TestCase):
    """
        functional testing class of the EventDeserialized

            test scenarios:
                1. EventDeserialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventDeserialized, EventSerializationEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1501,
            "serializationFormat": "json",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "deserialized-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 16001,
            "eventType": "eventDeserialized",
            "event": "Sensor node instance deserialized",
            "subEvent": "nodeImportedFromJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventDeserialized",
            "description": "Event deserialization notification event",
            "extraData": {"encoding": "utf-8", "source": "network_socket"},
            "classId": 39,
            "classLevel": 1,
            "classCode": 0x310,
            "className": "EventDeserialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event deserialized event class",
            "tags": ["event", "deserialized", "transport"],
            "sourceName": "deserializer_service",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_deserialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventDeserialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1501
            assert evt.serializationFormat == "json"
            assert evt.targetId == 42

            deserializedInstance = Event(id=130, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert evt.set_target_from_instance(deserializedInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 130
            assert evt.targetClassUuid == deserializedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"serializationFormat": "bytes", "processed": True}) == True
            assert evt.serializationFormat == "bytes"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(deserializedInstance) == False
        assert evt.update({"serializationFormat": "dict"}) == False
        with self.assertRaises(PermissionError):
            evt.serializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventDeserialized(**self.baseData)

        try:
            raise evt
        except EventDeserialized as caughtEvent:
            assert caughtEvent.id == 1501
            assert caughtEvent.serializationFormat == "json"
            assert "serializationFormat: json" in str(caughtEvent)

        with self.assertRaises(EventSerializationEvent):
            raise evt
        with self.assertRaises(ClassSerializationEvent):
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
        sourceEvt = EventDeserialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventDeserialized.__init_from_dict__(exportedDict)
        fromJsonEvt = EventDeserialized.__init_from_json__(exportedJson)
        fromBytesEvt = EventDeserialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventDeserialized)
            assert isinstance(reconstructed, EventSerializationEvent)
            assert isinstance(reconstructed, ClassSerializationEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == sourceEvt.serializationFormat
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = EventDeserialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventDeserialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventDeserialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "bytes"
        tamperedEvt = EventDeserialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventDeserialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.serializationFormat = "dict"
            differences = original.diff(cloneEvt)
            assert differences["serializationFormat"] == {"old": "json", "new": "dict"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDeserialized(
            serializationFormat="json_identity",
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
            eventType="eventSerializationEvent_identity",
            event="event deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDeserialized_identity",
            description="instance of event deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event deserialized event_identity",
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
                received = EventDeserialized.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventDeserialized.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventDeserialized(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
