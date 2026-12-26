"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classEvent import *

class Test_classEvent_f(unittest.TestCase):
    """
        functional testing class of the ClassEvent

            test scenarios:
                1. ClassEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 501,
            "targetId": 42,
            "targetClassUuid": "target-uuid-1234",
            "targetClassName": "RelayModule",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 6001,
            "eventType": "classEvent",
            "event": "Target class state changed",
            "subEvent": "relaySwitched",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassEvent",
            "description": "Class lifecycle event",
            "extraData": {"channel": 2, "state": "ON"},
            "classId": 25,
            "classLevel": 1,
            "classCode": 0x250,
            "className": "ClassEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class event base class",
            "tags": ["class", "target", "lifecycle"],
            "sourceName": "device_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 501
            assert evt.targetId == 42
            assert evt.targetClassName == "RelayModule"
            assert evt.processed == False

            # Liaison dynamique à une nouvelle instance MainClass
            newDevice = MainClass(
                id=88,
                className="DimmerModule",
                classId=18,
                classCode=0x180
            )
            assert evt.set_target_from_instance(newDevice) == True
            assert evt.targetId == 88
            assert evt.targetClassUuid == newDevice.uuid
            assert evt.targetClassName == "DimmerModule"
            assert evt.targetClassId == 18
            assert evt.targetClassCode == 0x180

            # Traitement et remise en attente
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Mise à jour groupée
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetId": 99,
                "subEvent": "dimmerAdjusted",
                "processed": True
            }) == True
            assert evt.targetId == 99
            assert evt.subEvent == "dimmerAdjusted"
            assert evt.processed == True

        # Verrouillage (readOnly) : aucune modification de cible ou de statut autorisée
        assert evt.lock() == True
        assert evt.set_target_from_instance(newDevice) == False
        assert evt.untreat() == False
        assert evt.update({"targetId": 100}) == False

        with self.assertRaises(PermissionError):
            evt.targetId = 100

        # Déverrouillage
        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False


    def test_scenario_exception_raising_and_catching(self):
        evt = ClassEvent(**self.baseData)

        # 1. Capture ciblée via ClassEvent
        try:
            raise evt
        except ClassEvent as caughtEvent:
            assert caughtEvent.id == 501
            assert caughtEvent.targetId == 42
            assert caughtEvent.targetClassName == "RelayModule"
            assert caughtEvent.event == "Target class state changed"
            assert caughtEvent.args == ("Target class state changed",)
            assert "targetId: 42" in str(caughtEvent)

        # 2. Capture polymorphique via Event
        with self.assertRaises(Event):
            raise evt

        # 3. Capture générique via Exception
        with self.assertRaises(Exception):
            raise evt


    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ClassEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.targetClassName == sourceEvt.targetClassName
            assert reconstructed.targetClassId == sourceEvt.targetClassId
            assert reconstructed.targetClassCode == sourceEvt.targetClassCode

        targetEvt = ClassEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt


    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        # Altération de l'identifiant de la classe cible en transit
        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum


    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.targetId == original.targetId
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        # Changement de cible sur le clone et extraction des différences
        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetId = 77
            cloneEvt.targetClassName = "UpdatedRelayModule"

            differences = original.diff(cloneEvt)
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 77}
            assert "targetClassName" in differences
            assert differences["targetClassName"] == {"old": "RelayModule", "new": "UpdatedRelayModule"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassEvent(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classEvent_identity",
            event="class event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassEvent_identity",
            description="instance of class event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class event of the core_identity",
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
                received = ClassEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ClassEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ClassEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
