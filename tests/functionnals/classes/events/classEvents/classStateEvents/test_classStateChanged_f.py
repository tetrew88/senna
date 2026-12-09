"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *

class Test_classStateChanged_f(unittest.TestCase):
    """
        functional testing class of the ClassStateChanged

            test scenarios:
                1. ClassStateChanged lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassStateChanged, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "stateName": "isActive",
            "oldState": "False",
            "newState": "True",
            "targetId": 42,
            "targetClassUuid": "state-changed-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 21001,
            "eventType": "classStateChanged",
            "event": "Sensor node active state changed",
            "subEvent": "activeStateTransition",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassStateChanged",
            "description": "Class state transition notification event",
            "extraData": {"trigger": "heartbeat_restored"},
            "classId": 44,
            "classLevel": 1,
            "classCode": 0x315,
            "className": "ClassStateChanged",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class state changed event class",
            "tags": ["class", "state", "transition"],
            "sourceName": "state_monitor",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_state_changed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassStateChanged(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 2001
            assert evt.stateName == "isActive"
            assert evt.oldState == "False"
            assert evt.newState == "True"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'un changement d'état réel sur une instance MainClass
            targetInstance = MainClass(
                id=155,
                readOnly=False,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220,
                classLevel=1
            )
            oldLevel = str(targetInstance.classLevel)
            targetInstance.classLevel = 3
            newLevel = str(targetInstance.classLevel)

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.update({
                "stateName": "classLevel",
                "oldState": oldLevel,
                "newState": newLevel
            }) == True

            assert evt.targetId == 155
            assert evt.targetClassUuid == targetInstance.uuid
            assert evt.stateName == "classLevel"
            assert evt.oldState == "1"
            assert evt.newState == "3"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.untreat() == False
        assert evt.update({"newState": "0"}) == False

        with self.assertRaises(PermissionError):
            evt.newState = "0"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassStateChanged(**self.baseData)

        try:
            raise evt
        except ClassStateChanged as caughtEvent:
            assert caughtEvent.id == 2001
            assert caughtEvent.stateName == "isActive"
            assert caughtEvent.oldState == "False"
            assert caughtEvent.newState == "True"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Sensor node active state changed"
            assert caughtEvent.args == ("Sensor node active state changed",)
            assert "stateName: isActive" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassStateChanged(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassStateChanged.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassStateChanged.__init_from_json__(exportedJson)
        fromBytesEvt = ClassStateChanged.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassStateChanged)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.stateName == sourceEvt.stateName
            assert reconstructed.oldState == sourceEvt.oldState
            assert reconstructed.newState == sourceEvt.newState
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.eventType == "classStateChanged"

        targetEvt = ClassStateChanged(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassStateChanged(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassStateChanged(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = ClassStateChanged(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassStateChanged(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.stateName == original.stateName
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.stateName = "priority"
            cloneEvt.oldState = "1"
            cloneEvt.newState = "3"

            differences = original.diff(cloneEvt)
            assert "stateName" in differences
            assert differences["stateName"] == {"old": "isActive", "new": "priority"}
            assert "oldState" in differences
            assert differences["oldState"] == {"old": "False", "new": "1"}
            assert "newState" in differences
            assert differences["newState"] == {"old": "True", "new": "3"}