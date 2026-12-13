"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsUpdated import *

class Test_classTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the ClassTagsUpdated

            test scenarios:
                1. ClassTagsUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTagsUpdated, ClassTagsEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3401,
            "tagAction": "updated",
            "targetTag": "production",
            "targetId": 42,
            "targetClassUuid": "tags-updated-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 35001,
            "eventType": "classTagsEvent",
            "event": "Sensor node tags updated",
            "subEvent": "tagsReplaced",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTagsUpdated",
            "description": "Class tags update notification event",
            "extraData": {"newTags": ["production", "v2"]},
            "classId": 58,
            "classLevel": 1,
            "classCode": 0x329,
            "className": "ClassTagsUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class tags updated event class",
            "tags": ["class", "tags", "updated"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_tags_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTagsUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.tagAction == "updated"
            assert evt.targetTag == "production"

            targetInstance = MainClass(id=220, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            targetInstance.tags = ["production", "v2"]
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 220
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetTag": "v2", "processed": True}) == True
            assert evt.targetTag == "v2"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetTag": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetTag = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTagsUpdated(**self.baseData)

        try:
            raise evt
        except ClassTagsUpdated as caughtEvent:
            assert caughtEvent.id == 3401
            assert caughtEvent.tagAction == "updated"
            assert "tagAction: updated" in str(caughtEvent)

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
        sourceEvt = ClassTagsUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTagsUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTagsUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTagsUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTagsUpdated)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.tagAction == "updated"
            assert reconstructed.targetTag == sourceEvt.targetTag

        targetEvt = ClassTagsUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTagsUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTagsUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = ClassTagsUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTagsUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTag = "staging"
            differences = original.diff(cloneEvt)
            assert differences["targetTag"] == {"old": "production", "new": "staging"}
