"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventMetadataEvent import *

class Test_eventMetadataEvent_f(unittest.TestCase):
    """
        functional testing class of the EventMetadataEvent

            test scenarios:
                1. EventMetadataEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventMetadataEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2601,
            "metadataField": "extraData",
            "modifiedKeys": ["firmwareVersion", "calibrationDate"],
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "metadata-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 27001,
            "eventType": "eventMetadataEvent",
            "event": "Sensor node metadata updated",
            "subEvent": "extraDataModified",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventMetadataEvent",
            "description": "Event metadata base event",
            "extraData": {"operator": "admin"},
            "classId": 50,
            "classLevel": 1,
            "classCode": 0x321,
            "className": "EventMetadataEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event metadata event class",
            "tags": ["event", "metadata", "audit"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_metadata_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventMetadataEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "extraData"
            assert evt.modifiedKeys == ["firmwareVersion", "calibrationDate"]
            assert evt.targetId == 42

            targetInstance = Event(id=185, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            targetInstance.extraData = {"zone": "living_room", "offset": -0.5}
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 185
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"metadataField": "description", "modifiedKeys": [], "processed": True}) == True
            assert evt.metadataField == "description"
            assert evt.modifiedKeys == []
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventMetadataEvent(**self.baseData)

        try:
            raise evt
        except EventMetadataEvent as caughtEvent:
            assert caughtEvent.id == 2601
            assert caughtEvent.metadataField == "extraData"
            assert "metadataField: extraData" in str(caughtEvent)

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
        sourceEvt = EventMetadataEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventMetadataEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = EventMetadataEvent.__init_from_json__(exportedJson)
        fromBytesEvt = EventMetadataEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == sourceEvt.metadataField
            assert reconstructed.modifiedKeys == sourceEvt.modifiedKeys

        targetEvt = EventMetadataEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventMetadataEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventMetadataEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "tamperedField"
        tamperedEvt = EventMetadataEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventMetadataEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.metadataField = "sourceName"
            cloneEvt.modifiedKeys = ["source"]
            differences = original.diff(cloneEvt)
            assert differences["metadataField"] == {"old": "extraData", "new": "sourceName"}
            assert differences["modifiedKeys"] == {"old": ["firmwareVersion", "calibrationDate"], "new": ["source"]}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            event="event metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventMetadataEvent_identity",
            description="instance of event metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event metadata event_identity",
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
                received = EventMetadataEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventMetadataEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventMetadataEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    def test_scenario_source_data_reused_after_modifiedKeys(self):
        data = ["description"]
        first = EventMetadataEvent(modifiedKeys=data, readOnly=False)
        data.append("intrus")
        second = EventMetadataEvent(modifiedKeys=data, readOnly=False)

        assert first.modifiedKeys != second.modifiedKeys
