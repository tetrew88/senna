"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *
from classes.events.errors.error import *

class Test_unknownEvent_f(unittest.TestCase):
    """
        functional testing class of the UnknownEvent

            test scenarios:
                1. UnknownEvent lifecycle & processing state (treat, untreat, update, lock/unlock)
                2. Exception raising & hierarchical catching behavior (UnknownEvent, Event, Exception — distinct from Error)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 5001,
            "eventId": 51001,
            "eventType": "unknownEvent",
            "event": "Unrecognized incoming payload event",
            "subEvent": "unmappedOpcode",
            "eventCode": 404,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "UnknownEvent",
            "description": "Fallback event for unrecognized signals",
            "extraData": {"rawOpcode": "0xFF"},
            "classId": 80,
            "classLevel": 1,
            "classCode": 0x400,
            "className": "UnknownEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Unknown event class",
            "tags": ["unknown", "event", "fallback"],
            "sourceName": "event_dispatcher",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_unknown_event_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = UnknownEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.eventType == "unknownEvent"
            assert not isinstance(evt, Error)

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "archivedUnknown", "processed": True}) == True
            assert evt.subEvent == "archivedUnknown"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.subEvent = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = UnknownEvent(**self.baseData)

        try:
            raise evt
        except UnknownEvent as caughtEvent:
            assert caughtEvent.id == 5001
            assert caughtEvent.eventType == "unknownEvent"
            assert "eventType: unknownEvent" in str(caughtEvent)

        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = UnknownEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = UnknownEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = UnknownEvent.__init_from_json__(exportedJson)
        fromBytesEvt = UnknownEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, UnknownEvent)
            assert isinstance(reconstructed, Event)
            assert not isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.eventType == "unknownEvent"

        targetEvt = UnknownEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = UnknownEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = UnknownEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["subEvent"] = "tamperedSubEvent"
        tamperedEvt = UnknownEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = UnknownEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.subEvent = "reclassifiedEvent"
            differences = original.diff(cloneEvt)
            assert differences["subEvent"] == {"old": "unmappedOpcode", "new": "reclassifiedEvent"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return UnknownEvent(
            eventId=1,
            eventType="unknownEvent_identity",
            event="unknown event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="UnknownEvent_identity",
            description="instance of unknown event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="UnknownEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an unknown event_identity",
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
                received = UnknownEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = UnknownEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = UnknownEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
