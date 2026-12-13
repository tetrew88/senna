"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *

class Test_classIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the ClassIdentityUpdated

            test scenarios:
                1. ClassIdentityUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassIdentityUpdated, ClassMetadataEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3601,
            "metadataField": "identity",
            "modifiedKeys": ["className", "classId", "classCode"],
            "targetId": 42,
            "targetClassUuid": "identity-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 37001,
            "eventType": "classMetadataEvent",
            "event": "Sensor node identity updated",
            "subEvent": "identityReassigned",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassIdentityUpdated",
            "description": "Class identity update notification event",
            "extraData": {"reason": "migration"},
            "classId": 60,
            "classLevel": 1,
            "classCode": 0x331,
            "className": "ClassIdentityUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class identity updated event class",
            "tags": ["class", "identity", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_identity_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassIdentityUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "identity"
            assert evt.modifiedKeys == ["className", "classId", "classCode"]
            assert evt.targetId == 42

            targetInstance = MainClass(id=240, readOnly=False, className="SmartThermostat", classId=25, classCode=0x250)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 240
            assert evt.targetClassName == "SmartThermostat"
            assert evt.targetClassId == 25
            assert evt.targetClassCode == 0x250

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"modifiedKeys": ["classLevel", "instanceVersion"], "processed": True}) == True
            assert evt.modifiedKeys == ["classLevel", "instanceVersion"]
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"modifiedKeys": ["forged"]}) == False
        with self.assertRaises(PermissionError):
            evt.modifiedKeys = ["forged"]

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassIdentityUpdated(**self.baseData)

        try:
            raise evt
        except ClassIdentityUpdated as caughtEvent:
            assert caughtEvent.id == 3601
            assert caughtEvent.metadataField == "identity"
            assert "metadataField: identity" in str(caughtEvent)

        with self.assertRaises(ClassMetadataEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassIdentityUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassIdentityUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassIdentityUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassIdentityUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassIdentityUpdated)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "identity"
            assert reconstructed.modifiedKeys == sourceEvt.modifiedKeys

        targetEvt = ClassIdentityUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassIdentityUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassIdentityUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["modifiedKeys"] = ["tamperedIdentityKey"]
        tamperedEvt = ClassIdentityUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassIdentityUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.modifiedKeys = ["classType"]
            differences = original.diff(cloneEvt)
            assert differences["modifiedKeys"] == {
                "old": ["className", "classId", "classCode"],
                "new": ["classType"]
            }
