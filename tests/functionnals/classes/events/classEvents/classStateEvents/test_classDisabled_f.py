"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_f(unittest.TestCase):
    """
        functional testing class of the ClassDisabled

            test scenarios:
                1. ClassDisabled lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassDisabled, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1001,
            "targetId": 42,
            "targetClassUuid": "disabled-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 11001,
            "eventType": "classDisabled",
            "event": "Sensor node instance disabled",
            "subEvent": "nodeDisabled",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassDisabled",
            "description": "Class deactivation notification event",
            "extraData": {"previousState": True, "newState": False},
            "classId": 34,
            "classLevel": 1,
            "classCode": 0x305,
            "className": "ClassDisabled",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class disabled event class",
            "tags": ["class", "disabled", "lifecycle"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 1
        }
        
    def test_scenario_class_disabled_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassDisabled(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1001
            assert evt.targetId == 42
            assert evt.targetClassName == "SensorNode"
            assert evt.processed == False

            # Liaison dynamique avec l'instance désactivée
            disabledInstance = MainClass(
                id=118,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(disabledInstance) == True
            assert evt.targetId == 118
            assert evt.targetClassUuid == disabledInstance.uuid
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
                "targetId": 119,
                "subEvent": "thermostatDisabled",
                "processed": True
            }) == True
            assert evt.targetId == 119
            assert evt.subEvent == "thermostatDisabled"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(disabledInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetId": 999}) == False

        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassDisabled(**self.baseData)

        try:
            raise evt
        except ClassDisabled as caughtEvent:
            assert caughtEvent.id == 1001
            assert caughtEvent.targetId == 42
            assert caughtEvent.targetClassName == "SensorNode"
            assert caughtEvent.event == "Sensor node instance disabled"
            assert caughtEvent.args == ("Sensor node instance disabled",)
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassDisabled(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassDisabled.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassDisabled.__init_from_json__(exportedJson)
        fromBytesEvt = ClassDisabled.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassDisabled)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.targetClassName == sourceEvt.targetClassName
            assert reconstructed.eventType == "classDisabled"

        targetEvt = ClassDisabled(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassDisabled(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassDisabled(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassDisabled(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassDisabled(**self.baseData)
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
            cloneEvt.targetClassName = "DisabledSensorNode"

            differences = original.diff(cloneEvt)
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}
            assert "targetClassName" in differences
            assert differences["targetClassName"] == {"old": "SensorNode", "new": "DisabledSensorNode"}