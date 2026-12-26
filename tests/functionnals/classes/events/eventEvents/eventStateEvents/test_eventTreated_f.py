"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventTreated import *

class Test_eventTreated_f(unittest.TestCase):
    """
        functional testing class of the EventTreated

            test scenarios:
                1. EventTreated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (EventTreated, EventStateChanged, EventStateEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 901,
            "stateName": "processed",
            "oldState": "False",
            "newState": "True",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "treated-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 10001,
            "eventType": "eventTreated",
            "event": "Sensor node instance treated",
            "subEvent": "eventProcessed",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventTreated",
            "description": "Event treatment notification event",
            "extraData": {"previousState": False, "newState": True},
            "classId": 33,
            "classLevel": 1,
            "classCode": 0x304,
            "className": "EventTreated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event treated event class",
            "tags": ["event", "treated", "lifecycle"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_treated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventTreated(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 901
            assert evt.stateName == "processed"
            assert evt.oldState == "False"
            assert evt.newState == "True"
            assert evt.targetId == 42

            treatedInstance = Event(id=115, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert evt.set_target_from_instance(treatedInstance) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.targetId == 115
            assert evt.targetClassUuid == treatedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetId": 116, "subEvent": "systemEventUpdated", "processed": True}) == True
            assert evt.targetId == 116
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(treatedInstance) == False
        assert evt.update({"newState": "False"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "False"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventTreated(**self.baseData)

        try:
            raise evt
        except EventTreated as caughtEvent:
            assert caughtEvent.id == 901
            assert caughtEvent.stateName == "processed"
            assert "stateName: processed" in str(caughtEvent)

        with self.assertRaises(EventStateChanged):
            raise evt
        with self.assertRaises(EventStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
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
        sourceEvt = EventTreated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventTreated.__init_from_dict__(exportedDict)
        fromJsonEvt = EventTreated.__init_from_json__(exportedJson)
        fromBytesEvt = EventTreated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventTreated)
            assert isinstance(reconstructed, EventStateChanged)
            assert isinstance(reconstructed, EventStateEvent)
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == sourceEvt.stateName
            assert reconstructed.oldState == sourceEvt.oldState
            assert reconstructed.newState == sourceEvt.newState

        targetEvt = EventTreated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventTreated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventTreated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = EventTreated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventTreated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetId = 88
            differences = original.diff(cloneEvt)
            assert differences["targetId"] == {"old": 42, "new": 88}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTreated(
            stateName="processed_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="eventStateEvent_identity",
            event="event treated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTreated_identity",
            description="instance of event treated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event treated event_identity",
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
                received = EventTreated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventTreated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventTreated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
