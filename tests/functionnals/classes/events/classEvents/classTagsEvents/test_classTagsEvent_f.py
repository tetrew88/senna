"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *

class Test_classTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the ClassTagsEvent

            test scenarios:
                1. ClassTagsEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTagsEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1701,
            "tagAction": "added",
            "targetTag": "production_ready",
            "targetId": 42,
            "targetClassUuid": "tags-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 18001,
            "eventType": "classTagsEvent",
            "event": "Tag added to sensor node",
            "subEvent": "tagAdded",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTagsEvent",
            "description": "Class tags modification notification event",
            "extraData": {"totalTags": 3},
            "classId": 41,
            "classLevel": 1,
            "classCode": 0x312,
            "className": "ClassTagsEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class tags event class",
            "tags": ["class", "tags", "metadata"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_tags_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTagsEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1701
            assert evt.tagAction == "added"
            assert evt.targetTag == "production_ready"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'ajout de tag sur une instance MainClass réelle
            taggedInstance = MainClass(
                id=140,
                readOnly=False,
                className="ThermostatDevice",
                classId=22,
                classCode=0x220
            )
            taggedInstance.add_tag("calibrated")

            assert evt.set_target_from_instance(taggedInstance) == True
            assert evt.targetId == 140
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "ThermostatDevice"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        # Mise à jour vers une suppression de tag
        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "tagAction": "removed",
                "targetTag": "calibrated",
                "subEvent": "tagRemoved",
                "processed": True
            }) == True
            assert evt.tagAction == "removed"
            assert evt.targetTag == "calibrated"
            assert evt.subEvent == "tagRemoved"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(taggedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"tagAction": "updated"}) == False

        with self.assertRaises(PermissionError):
            evt.tagAction = "updated"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTagsEvent(**self.baseData)

        try:
            raise evt
        except ClassTagsEvent as caughtEvent:
            assert caughtEvent.id == 1701
            assert caughtEvent.tagAction == "added"
            assert caughtEvent.targetTag == "production_ready"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag added to sensor node"
            assert caughtEvent.args == ("Tag added to sensor node",)
            assert "tagAction: added" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt

        with self.assertRaises(Event):
            raise evt

        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassTagsEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTagsEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTagsEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTagsEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.targetClassUuid == sourceEvt.targetClassUuid
            assert reconstructed.eventType == "classTagsEvent"

        targetEvt = ClassTagsEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTagsEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTagsEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["tagAction"] = "removed"
        tamperedEvt = ClassTagsEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTagsEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.tagAction == original.tagAction
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.tagAction = "removed"
            cloneEvt.targetTag = "deprecated"

            differences = original.diff(cloneEvt)
            assert "tagAction" in differences
            assert differences["tagAction"] == {"old": "added", "new": "removed"}
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "production_ready", "new": "deprecated"}