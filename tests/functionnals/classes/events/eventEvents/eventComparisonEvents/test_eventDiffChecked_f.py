"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventDiffChecked import *

class Test_eventDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the EventDiffChecked

            test scenarios:
                1. EventDiffChecked lifecycle & automated comparison via compare_instances()
                2. Exception raising & hierarchical catching behavior (EventDiffChecked, EventComparisonEvent, ClassEvent, EventEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3201,
            "differences": {"priority": {"old": 1, "new": 3}},
            "isEqual": False,
            "comparedId": 43,
            "comparedClassUuid": "compared-diff-uuid-5678",
            "comparedClassName": "SensorEvent",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "primary-diff-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 33001,
            "eventType": "eventComparisonEvent",
            "event": "Sensor node diff checked",
            "subEvent": "stateDivergenceDetected",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "EventDiffChecked",
            "description": "Event diff check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 56,
            "classLevel": 1,
            "classCode": 0x327,
            "className": "EventDiffChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event diff checked event class",
            "tags": ["event", "diff", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_event_diff_checked_lifecycle_and_compare_instances(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = EventDiffChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = Event(id=70, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.compare_instances(instA, instB) == True
            assert evt.targetEventId == 505
            assert evt.targetEventType == "systemEvent"
            assert evt.targetEventName == "system ready"
            assert evt.targetEventCode == 202
            assert evt.isEqual == True
            assert evt.differences == {}
            assert evt.targetId == 70
            assert evt.comparedId == 70

            instB.priority = 3
            assert evt.compare_instances(instA, instB) == True
            assert evt.isEqual == False
            assert evt.differences["priority"] == {"old": 1, "new": 3}

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.compare_instances(instA, instB) == False
        with self.assertRaises(PermissionError):
            evt.isEqual = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = EventDiffChecked(**self.baseData)

        try:
            raise evt
        except EventDiffChecked as caughtEvent:
            assert caughtEvent.id == 3201
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(EventComparisonEvent):
            raise evt
        with self.assertRaises(ClassComparisonEvent):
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
        sourceEvt = EventDiffChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = EventDiffChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = EventDiffChecked.__init_from_json__(exportedJson)
        fromBytesEvt = EventDiffChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, EventDiffChecked)
            assert isinstance(reconstructed, EventComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, EventEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.differences == sourceEvt.differences
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = EventDiffChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = EventDiffChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = EventDiffChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = EventDiffChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventDiffChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isEqual = True
            cloneEvt.differences = {}
            differences = original.diff(cloneEvt)
            assert differences["isEqual"] == {"old": False, "new": True}
            assert differences["differences"] == {
                "old": {"priority": {"old": 1, "new": 3}},
                "new": {}
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="eventComparisonEvent_identity",
            event="event diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDiffChecked_identity",
            description="instance of event diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event diff checked event_identity",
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
                received = EventDiffChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventDiffChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventDiffChecked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    def test_scenario_source_data_reused_after_differences(self):
        data = {"audit": {"history": [1]}}
        first = EventDiffChecked(differences=data, readOnly=False)
        data["audit"]["history"].append(2)
        second = EventDiffChecked(differences=data, readOnly=False)

        assert first.differences != second.differences
