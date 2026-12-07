"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classCreated import *

class Test_classCreated_f(unittest.TestCase):
    """
        functional testing class of the ClassCreated

            test scenarios:
                1. ClassCreated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassCreated, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 601,
            "targetId": 42,
            "targetClassUuid": "created-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 7001,
            "eventType": "classCreated",
            "event": "New sensor node instantiated",
            "subEvent": "nodeRegistered",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassCreated",
            "description": "Class creation notification event",
            "extraData": {"zone": "salon", "firmware": "1.0.2"},
            "classId": 30,
            "classLevel": 1,
            "classCode": 0x301,
            "className": "ClassCreated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class created event class",
            "tags": ["class", "created", "lifecycle"],
            "sourceName": "factory_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_created_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassCreated(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 601
            assert evt.targetId == 42
            assert evt.targetClassName == "SensorNode"
            assert evt.processed == False

            # Liaison dynamique avec l'instance nouvellement créée
            createdInstance = MainClass(
                id=105,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(createdInstance) == True
            assert evt.targetId == 105
            assert evt.targetClassUuid == createdInstance.uuid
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
                "targetId": 106,
                "subEvent": "thermostatProvisioned",
                "processed": True
            }) == True
            assert evt.targetId == 106
            assert evt.subEvent == "thermostatProvisioned"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(createdInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetId": 999}) == False

        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassCreated(**self.baseData)

        try:
            raise evt
        except ClassCreated as caughtEvent:
            assert caughtEvent.id == 601
            assert caughtEvent.targetId == 42
            assert caughtEvent.targetClassName == "SensorNode"
            assert caughtEvent.event == "New sensor node instantiated"
            assert caughtEvent.args == ("New sensor node instantiated",)
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassCreated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassCreated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassCreated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassCreated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassCreated)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.targetClassName == sourceEvt.targetClassName
            assert reconstructed.eventType == "classCreated"

        targetEvt = ClassCreated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt


    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassCreated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassCreated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassCreated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassCreated(**self.baseData)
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
            cloneEvt.targetClassName = "UpdatedSensorNode"

            differences = original.diff(cloneEvt)
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}
            assert "targetClassName" in differences
            assert differences["targetClassName"] == {"old": "SensorNode", "new": "UpdatedSensorNode"}