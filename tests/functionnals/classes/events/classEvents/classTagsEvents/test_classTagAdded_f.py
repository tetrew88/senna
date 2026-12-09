"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *

class Test_classTagAdded_f(unittest.TestCase):
    """
        functional testing class of the ClassTagAdded

            test scenarios:
                1. ClassTagAdded lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTagAdded, ClassTagsEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1801,
            "targetTag": "production_ready",
            "tagAction": "added",
            "targetId": 42,
            "targetClassUuid": "tag-added-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 19001,
            "eventType": "classTagAdded",
            "event": "Tag added to sensor node",
            "subEvent": "tagAdded",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTagAdded",
            "description": "Class tag addition notification event",
            "extraData": {"totalTags": 3},
            "classId": 42,
            "classLevel": 1,
            "classCode": 0x313,
            "className": "ClassTagAdded",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class tag added event class",
            "tags": ["class", "tag", "added"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_tag_added_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTagAdded(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1801
            assert evt.tagAction == "added"
            assert evt.targetTag == "production_ready"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'ajout réel de tag sur une instance MainClass
            taggedInstance = MainClass(
                id=145,
                readOnly=False,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            taggedInstance.add_tag("calibrated")

            assert evt.set_target_from_instance(taggedInstance) == True
            assert evt.targetId == 145
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetTag": "calibrated",
                "subEvent": "thermostatTagAdded",
                "processed": True
            }) == True
            assert evt.targetTag == "calibrated"
            assert evt.subEvent == "thermostatTagAdded"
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
        evt = ClassTagAdded(**self.baseData)

        try:
            raise evt
        except ClassTagAdded as caughtEvent:
            assert caughtEvent.id == 1801
            assert caughtEvent.tagAction == "added"
            assert caughtEvent.targetTag == "production_ready"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag added to sensor node"
            assert caughtEvent.args == ("Tag added to sensor node",)
            assert "targetTag: production_ready" in str(caughtEvent)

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
        sourceEvt = ClassTagAdded(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTagAdded.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTagAdded.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTagAdded.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTagAdded)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.eventType == "classTagAdded"

        targetEvt = ClassTagAdded(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTagAdded(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTagAdded(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = ClassTagAdded(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTagAdded(**self.baseData)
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
            cloneEvt.targetTag = "verified_sensor"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "production_ready", "new": "verified_sensor"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}