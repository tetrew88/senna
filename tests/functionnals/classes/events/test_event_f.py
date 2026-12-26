"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.event import *

class Test_event_f(unittest.TestCase):
    """
        functional testing class of the Event

            test scenarios:
                1. Event lifecycle (creation -> update -> treat -> untreat -> lock -> unlock)
                2. Exception raising & catching behavior (Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 101,
            "eventId": 5001,
            "eventType": "systemAlert",
            "event": "Temperature threshold exceeded",
            "subEvent": "highTempWarning",
            "eventCode": 301,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "Event",
            "description": "High temperature warning event",
            "extraData": {"sensor": "temp_salon", "value": 28.5},
            "classId": 20,
            "classLevel": 2,
            "classCode": 0x201,
            "className": "TempAlertEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Alert event class",
            "tags": ["alert", "salon"],
            "sourceName": "node_salon",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_event_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = Event(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 101
            assert evt.eventId == 5001
            assert evt.processed == False

            # Traitement de l'événement par un worker
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.instanceVersion == 2

            # Remise en file d'attente (untreat)
            assert evt.untreat() == True
            assert evt.processed == False
            assert evt.instanceVersion == 3

        # Mise à jour de la sévérité et du sous-événement
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "eventLevel": 3,
                "eventCode": 500,
                "subEvent": "criticalTempAlert",
                "processed": True
            }) == True
            assert evt.eventLevel == 3
            assert evt.eventCode == 500
            assert evt.subEvent == "criticalTempAlert"
            assert evt.processed == True

        # Verrouillage (readOnly) : aucune modification de statut n'est plus autorisée
        assert evt.lock() == True
        assert evt.untreat() == False
        assert evt.treat() == False
        assert evt.update({"eventLevel": 1}) == False

        with self.assertRaises(PermissionError):
            evt.processed = False

        # Déverrouillage puis reprise du contrôle
        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = Event(**self.baseData)

        # Capture ciblée via Event
        try:
            raise evt
        except Event as caughtEvent:
            assert caughtEvent.id == 101
            assert caughtEvent.eventId == 5001
            assert caughtEvent.event == "Temperature threshold exceeded"
            assert caughtEvent.args == ("Temperature threshold exceeded",)
            assert "event: Temperature threshold exceeded" in str(caughtEvent)

        # Capture générique via Exception
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = Event(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        assert isinstance(exportedDict, dict)
        assert isinstance(exportedJson, str)
        assert isinstance(exportedBytes, bytes)

        # Reconstruction via méthodes statiques (__init_from_*)
        fromDictEvt = Event.__init_from_dict__(exportedDict)
        fromJsonEvt = Event.__init_from_json__(exportedJson)
        fromBytesEvt = Event.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.eventId == sourceEvt.eventId
            assert reconstructed.eventType == sourceEvt.eventType
            assert reconstructed.event == sourceEvt.event
            assert reconstructed.eventDatetimeIsoFormat == sourceEvt.eventDatetimeIsoFormat

        # Hydratation d'une instance existante via from_bytes
        targetEvt = Event(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = Event(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = Event(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        # Altération du message ou du niveau de l'événement en transit
        tamperedDict = transmittedDict.copy()
        tamperedDict["eventLevel"] = 0
        tamperedEvt = Event(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = Event(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.eventId == original.eventId
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        # Traitement du clone et extraction des différences
        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.treat()
            cloneEvt.eventCode = 200

            differences = original.diff(cloneEvt)
            assert "processed" in differences
            assert differences["processed"] == {"old": False, "new": True}
            assert "eventCode" in differences
            assert differences["eventCode"] == {"old": 301, "new": 200}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return Event(
            eventId=1,
            eventType="event_identity",
            event="event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="Event_identity",
            description="instance of event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="Event_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event of the core_identity",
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
                received = Event.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = Event.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = Event(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
