"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *

class Test_classActivated_f(unittest.TestCase):
    """
        functional testing class of the ClassActivated

            test scenarios:
                1. ClassActivated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassActivated, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 901,
            "targetId": 42,
            "targetClassUuid": "activated-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 10001,
            "eventType": "classActivated",
            "event": "Sensor node instance activated",
            "subEvent": "nodeEnabled",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassActivated",
            "description": "Class activation notification event",
            "extraData": {"previousState": False, "newState": True},
            "classId": 33,
            "classLevel": 1,
            "classCode": 0x304,
            "className": "ClassActivated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class activated event class",
            "tags": ["class", "activated", "lifecycle"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_activated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassActivated(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 901
            assert evt.targetId == 42
            assert evt.targetClassName == "SensorNode"
            assert evt.processed == False

            # Liaison dynamique avec l'instance activée
            activatedInstance = MainClass(
                id=115,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(activatedInstance) == True
            assert evt.targetId == 115
            assert evt.targetClassUuid == activatedInstance.uuid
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
                "targetId": 116,
                "subEvent": "thermostatEnabled",
                "processed": True
            }) == True
            assert evt.targetId == 116
            assert evt.subEvent == "thermostatEnabled"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(activatedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetId": 999}) == False

        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassActivated(**self.baseData)

        try:
            raise evt
        except ClassActivated as caughtEvent:
            assert caughtEvent.id == 901
            assert caughtEvent.targetId == 42
            assert caughtEvent.targetClassName == "SensorNode"
            assert caughtEvent.event == "Sensor node instance activated"
            assert caughtEvent.args == ("Sensor node instance activated",)
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassActivated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassActivated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassActivated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassActivated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassActivated)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.targetClassName == sourceEvt.targetClassName
            assert reconstructed.eventType == "classActivated"

        targetEvt = ClassActivated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassActivated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassActivated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassActivated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassActivated(**self.baseData)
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
            cloneEvt.targetClassName = "ActivatedSensorNode"

            differences = original.diff(cloneEvt)
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}
            assert "targetClassName" in differences
            assert differences["targetClassName"] == {"old": "SensorNode", "new": "ActivatedSensorNode"}