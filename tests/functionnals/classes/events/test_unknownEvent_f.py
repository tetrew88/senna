"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *

class Test_unknownEvent_f(unittest.TestCase):
    """
        functional testing class of the UnknownEvent

            test scenarios:
                1. UnknownEvent lifecycle (creation -> update -> treat -> untreat -> lock -> unlock)
                2. Exception raising & hierarchical catching behavior (UnknownEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 301,
            "eventId": 7001,
            "eventType": "unknownEvent",
            "event": "Unrecognized event received from node",
            "subEvent": "unmappedEventType",
            "eventCode": 404,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "UnknownEvent",
            "description": "Unknown event raised by router",
            "extraData": {"rawType": "custom_ping_v2", "sourceIp": "192.168.1.45"},
            "classId": 40,
            "classLevel": 2,
            "classCode": 0x404,
            "className": "UnknownEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Unknown event error class",
            "tags": ["error", "unknown", "routing"],
            "sourceName": "event_router",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_unknown_event_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = UnknownEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 301
            assert evt.eventId == 7001
            assert evt.processed == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.instanceVersion == 2

            assert evt.untreat() == True
            assert evt.processed == False
            assert evt.instanceVersion == 3

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "eventLevel": 3,
                "subEvent": "maliciousUnknownPayload",
                "processed": True
            }) == True
            assert evt.eventLevel == 3
            assert evt.subEvent == "maliciousUnknownPayload"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.untreat() == False
        assert evt.treat() == False
        assert evt.update({"eventLevel": 1}) == False

        with self.assertRaises(PermissionError):
            evt.processed = False

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = UnknownEvent(**self.baseData)

        try:
            raise evt
        except UnknownEvent as caughtEvent:
            assert caughtEvent.id == 301
            assert caughtEvent.eventId == 7001
            assert caughtEvent.event == "Unrecognized event received from node"
            assert caughtEvent.args == ("Unrecognized event received from node",)
            assert "event: Unrecognized event received from node" in str(caughtEvent)

        with self.assertRaises(Error):
            raise evt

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
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.eventId == sourceEvt.eventId
            assert reconstructed.eventType == sourceEvt.eventType
            assert reconstructed.event == sourceEvt.event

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
        tamperedDict["eventCode"] = 200
        tamperedEvt = UnknownEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = UnknownEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.treat()
            cloneEvt.eventCode = 500

            differences = original.diff(cloneEvt)
            assert "processed" in differences
            assert differences["processed"] == {"old": False, "new": True}
            assert "eventCode" in differences
            assert differences["eventCode"] == {"old": 404, "new": 500}