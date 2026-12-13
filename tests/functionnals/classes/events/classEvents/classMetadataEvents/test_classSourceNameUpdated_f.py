"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classSourceNameUpdated import *

class Test_classSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the ClassSourceNameUpdated

            test scenarios:
                1. ClassSourceNameUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassSourceNameUpdated, ClassMetadataEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2901,
            "metadataField": "sourceName",
            "modifiedKeys": [],
            "targetId": 42,
            "targetClassUuid": "srcname-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 30001,
            "eventType": "classMetadataEvent",
            "event": "Sensor node source name updated",
            "subEvent": "sourceReassigned",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassSourceNameUpdated",
            "description": "Class sourceName update notification event",
            "extraData": {"oldSource": "senna core", "newSource": "mqtt_gateway_1"},
            "classId": 53,
            "classLevel": 1,
            "classCode": 0x324,
            "className": "ClassSourceNameUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class source name updated event class",
            "tags": ["class", "sourcename", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_sourcename_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassSourceNameUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "sourceName"
            assert evt.targetId == 42

            targetInstance = MainClass(id=205, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            targetInstance.sourceName = "mqtt_gateway_1"
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 205
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "sourceConfirmed", "processed": True}) == True
            assert evt.subEvent == "sourceConfirmed"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassSourceNameUpdated(**self.baseData)

        try:
            raise evt
        except ClassSourceNameUpdated as caughtEvent:
            assert caughtEvent.id == 2901
            assert caughtEvent.metadataField == "sourceName"
            assert "metadataField: sourceName" in str(caughtEvent)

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
        sourceEvt = ClassSourceNameUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassSourceNameUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassSourceNameUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassSourceNameUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassSourceNameUpdated)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "sourceName"
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassSourceNameUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassSourceNameUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassSourceNameUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["sourceName"] = "tampered_source"
        tamperedEvt = ClassSourceNameUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassSourceNameUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.sourceName = "updated_tracker"
            differences = original.diff(cloneEvt)
            assert differences["sourceName"] == {
                "old": "metadata_tracker",
                "new": "updated_tracker"
            }
