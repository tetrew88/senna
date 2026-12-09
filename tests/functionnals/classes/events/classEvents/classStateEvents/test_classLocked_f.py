"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *

class Test_classLocked_f(unittest.TestCase):
    """
        functional testing class of the ClassLocked

            test scenarios:
                1. ClassLocked lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassLocked, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1101,
            "targetId": 42,
            "targetClassUuid": "locked-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 12001,
            "eventType": "classLocked",
            "event": "Sensor node instance locked",
            "subEvent": "nodeLocked",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassLocked",
            "description": "Class lock notification event",
            "extraData": {"previousReadOnly": False, "newReadOnly": True},
            "classId": 35,
            "classLevel": 1,
            "classCode": 0x306,
            "className": "ClassLocked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class locked event class",
            "tags": ["class", "locked", "lifecycle"],
            "sourceName": "security_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_locked_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassLocked(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1101
            assert evt.targetId == 42
            assert evt.targetClassName == "SensorNode"
            assert evt.processed == False

            # Liaison dynamique avec l'instance verrouillée
            lockedInstance = MainClass(
                id=120,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(lockedInstance) == True
            assert evt.targetId == 120
            assert evt.targetClassUuid == lockedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"
            assert evt.targetClassId == 22
            assert evt.targetClassCode == 0x220

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetId": 121,
                "subEvent": "thermostatLocked",
                "processed": True
            }) == True
            assert evt.targetId == 121
            assert evt.subEvent == "thermostatLocked"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(lockedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetId": 999}) == False

        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassLocked(**self.baseData)

        try:
            raise evt
        except ClassLocked as caughtEvent:
            assert caughtEvent.id == 1101
            assert caughtEvent.targetId == 42
            assert caughtEvent.targetClassName == "SensorNode"
            assert caughtEvent.event == "Sensor node instance locked"
            assert caughtEvent.args == ("Sensor node instance locked",)
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassLocked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassLocked.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassLocked.__init_from_json__(exportedJson)
        fromBytesEvt = ClassLocked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassLocked)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.targetClassName == sourceEvt.targetClassName
            assert reconstructed.eventType == "classLocked"

        targetEvt = ClassLocked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt


    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassLocked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassLocked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassLocked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassLocked(**self.baseData)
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

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetId = 88
            cloneEvt.targetClassName = "LockedSensorNode"

            differences = original.diff(cloneEvt)
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}
            assert "targetClassName" in differences
            assert differences["targetClassName"] == {"old": "SensorNode", "new": "LockedSensorNode"}