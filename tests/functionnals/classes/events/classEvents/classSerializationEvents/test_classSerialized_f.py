"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *

class Test_classSerialized_f(unittest.TestCase):
    """
        functional testing class of the ClassSerialized

            test scenarios:
                1. ClassSerialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassSerialized, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1401,
            "serializationFormat": "json",
            "targetId": 42,
            "targetClassUuid": "serialized-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 15001,
            "eventType": "classSerialized",
            "event": "Sensor node instance serialized",
            "subEvent": "nodeExportedToJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassSerialized",
            "description": "Class serialization notification event",
            "extraData": {"encoding": "utf-8", "payloadSize": 512},
            "classId": 38,
            "classLevel": 1,
            "classCode": 0x309,
            "className": "ClassSerialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class serialized event class",
            "tags": ["class", "serialized", "transport"],
            "sourceName": "serializer_service",
            "timeToLive": 300,
            "priority": 1
        }
        
    def test_scenario_class_serialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassSerialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1401
            assert evt.serializationFormat == "json"
            assert evt.targetId == 42
            assert evt.processed == False

            # Liaison dynamique avec l'instance sérialisée
            serializedInstance = MainClass(
                id=125,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(serializedInstance) == True
            assert evt.targetId == 125
            assert evt.targetClassUuid == serializedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Mise à jour du format de sérialisation vers bytes
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "serializationFormat": "bytes",
                "subEvent": "thermostatEncodedToBytes",
                "processed": True
            }) == True
            assert evt.serializationFormat == "bytes"
            assert evt.subEvent == "thermostatEncodedToBytes"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(serializedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"serializationFormat": "dict"}) == False

        with self.assertRaises(PermissionError):
            evt.serializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassSerialized(**self.baseData)

        try:
            raise evt
        except ClassSerialized as caughtEvent:
            assert caughtEvent.id == 1401
            assert caughtEvent.serializationFormat == "json"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Sensor node instance serialized"
            assert caughtEvent.args == ("Sensor node instance serialized",)
            assert "serializationFormat: json" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassSerialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassSerialized.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassSerialized.__init_from_json__(exportedJson)
        fromBytesEvt = ClassSerialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassSerialized)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.serializationFormat == sourceEvt.serializationFormat
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.eventType == "classSerialized"

        targetEvt = ClassSerialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassSerialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassSerialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "bytes"
        tamperedEvt = ClassSerialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassSerialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.serializationFormat == original.serializationFormat
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.serializationFormat = "dict"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "serializationFormat" in differences
            assert differences["serializationFormat"] == {"old": "json", "new": "dict"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}