"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *

class Test_classDeserialized_f(unittest.TestCase):
    """
        functional testing class of the ClassDeserialized

            test scenarios:
                1. ClassDeserialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassDeserialized, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1501,
            "deserializationFormat": "json",
            "targetId": 42,
            "targetClassUuid": "deserialized-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 16001,
            "eventType": "classDeserialized",
            "event": "Sensor node instance deserialized",
            "subEvent": "nodeImportedFromJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassDeserialized",
            "description": "Class deserialization notification event",
            "extraData": {"encoding": "utf-8", "source": "network_socket"},
            "classId": 39,
            "classLevel": 1,
            "classCode": 0x310,
            "className": "ClassDeserialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class deserialized event class",
            "tags": ["class", "deserialized", "transport"],
            "sourceName": "deserializer_service",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_deserialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassDeserialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1501
            assert evt.deserializationFormat == "json"
            assert evt.targetId == 42
            assert evt.processed == False

            # Liaison dynamique avec l'instance reconstruite
            deserializedInstance = MainClass(
                id=130,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            assert evt.set_target_from_instance(deserializedInstance) == True
            assert evt.targetId == 130
            assert evt.targetClassUuid == deserializedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Mise à jour du format source vers bytes
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "deserializationFormat": "bytes",
                "subEvent": "thermostatDecodedFromBytes",
                "processed": True
            }) == True
            assert evt.deserializationFormat == "bytes"
            assert evt.subEvent == "thermostatDecodedFromBytes"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(deserializedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"deserializationFormat": "dict"}) == False

        with self.assertRaises(PermissionError):
            evt.deserializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassDeserialized(**self.baseData)

        try:
            raise evt
        except ClassDeserialized as caughtEvent:
            assert caughtEvent.id == 1501
            assert caughtEvent.deserializationFormat == "json"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Sensor node instance deserialized"
            assert caughtEvent.args == ("Sensor node instance deserialized",)
            assert "deserializationFormat: json" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassDeserialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassDeserialized.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassDeserialized.__init_from_json__(exportedJson)
        fromBytesEvt = ClassDeserialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassDeserialized)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.deserializationFormat == sourceEvt.deserializationFormat
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.eventType == "classDeserialized"

        targetEvt = ClassDeserialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassDeserialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassDeserialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["deserializationFormat"] = "bytes"
        tamperedEvt = ClassDeserialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassDeserialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.deserializationFormat == original.deserializationFormat
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.deserializationFormat = "dict"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "deserializationFormat" in differences
            assert differences["deserializationFormat"] == {"old": "json", "new": "dict"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}