"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *

class Test_classTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the ClassTagRemoved

            test scenarios:
                1. ClassTagRemoved lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTagRemoved, ClassTagsEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1901,
            "targetTag": "deprecated_firmware",
            "tagAction": "removed",
            "targetId": 42,
            "targetClassUuid": "tag-removed-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "classTagRemoved",
            "event": "Tag removed from sensor node",
            "subEvent": "tagRemoved",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTagRemoved",
            "description": "Class tag removal notification event",
            "extraData": {"remainingTags": 2},
            "classId": 43,
            "classLevel": 1,
            "classCode": 0x314,
            "className": "ClassTagRemoved",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class tag removed event class",
            "tags": ["class", "tag", "removed"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_tag_removed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTagRemoved(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1901
            assert evt.tagAction == "removed"
            assert evt.targetTag == "deprecated_firmware"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation de retrait réel de tag sur une instance MainClass
            taggedInstance = MainClass(
                id=150,
                readOnly=False,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220,
                tags=["calibrated", "legacy_mode"]
            )
            taggedInstance.remove_tag("legacy_mode")

            assert evt.set_target_from_instance(taggedInstance) == True
            assert evt.targetId == 150
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetTag": "legacy_mode",
                "subEvent": "thermostatTagRemoved",
                "processed": True
            }) == True
            assert evt.targetTag == "legacy_mode"
            assert evt.subEvent == "thermostatTagRemoved"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(taggedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetTag": "forged_tag"}) == False

        with self.assertRaises(PermissionError):
            evt.targetTag = "forged_tag"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTagRemoved(**self.baseData)

        try:
            raise evt
        except ClassTagRemoved as caughtEvent:
            assert caughtEvent.id == 1901
            assert caughtEvent.tagAction == "removed"
            assert caughtEvent.targetTag == "deprecated_firmware"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag removed from sensor node"
            assert caughtEvent.args == ("Tag removed from sensor node",)
            assert "targetTag: deprecated_firmware" in str(caughtEvent)

        with self.assertRaises(ClassTagsEvent):
            raise evt

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassTagRemoved(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTagRemoved.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTagRemoved.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTagRemoved.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTagRemoved)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.eventType == "classTagRemoved"

        targetEvt = ClassTagRemoved(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTagRemoved(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTagRemoved(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = ClassTagRemoved(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTagRemoved(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.targetTag == original.targetTag
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTag = "obsolete_sensor"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "deprecated_firmware", "new": "obsolete_sensor"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}