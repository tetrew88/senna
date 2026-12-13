"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classComparisonEvent import *

class Test_classComparisonEvent_f(unittest.TestCase):
    """
        functional testing class of the ClassComparisonEvent

            test scenarios:
                1. ClassComparisonEvent lifecycle & dual instance binding (set_target_from_instance + set_compared_from_instance)
                2. Exception raising & hierarchical catching behavior (ClassComparisonEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3101,
            "comparedId": 43,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorNode",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetId": 42,
            "targetClassUuid": "primary-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 32001,
            "eventType": "classComparisonEvent",
            "event": "Sensor node instances compared",
            "subEvent": "auditComparison",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassComparisonEvent",
            "description": "Class comparison base event",
            "extraData": {"operator": "audit_service"},
            "classId": 55,
            "classLevel": 1,
            "classCode": 0x326,
            "className": "ClassComparisonEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class comparison event class",
            "tags": ["class", "comparison", "audit"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_comparison_event_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassComparisonEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetId == 42
            assert evt.comparedId == 43

            firstInstance = MainClass(id=60, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            secondInstance = MainClass(id=61, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)

            assert evt.set_target_from_instance(firstInstance) == True
            assert evt.set_compared_from_instance(secondInstance) == True
            assert evt.targetId == 60
            assert evt.targetClassUuid == firstInstance.uuid
            assert evt.comparedId == 61
            assert evt.comparedClassUuid == secondInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"comparedId": 62, "processed": True}) == True
            assert evt.comparedId == 62
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(firstInstance) == False
        assert evt.set_compared_from_instance(secondInstance) == False
        assert evt.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.comparedId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassComparisonEvent(**self.baseData)

        try:
            raise evt
        except ClassComparisonEvent as caughtEvent:
            assert caughtEvent.id == 3101
            assert caughtEvent.comparedId == 43
            assert "comparedId: 43" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassComparisonEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassComparisonEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassComparisonEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ClassComparisonEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == sourceEvt.comparedId
            assert reconstructed.comparedClassUuid == sourceEvt.comparedClassUuid
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassComparisonEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassComparisonEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassComparisonEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 999
        tamperedEvt = ClassComparisonEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassComparisonEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.comparedId = 88
            differences = original.diff(cloneEvt)
            assert differences["comparedId"] == {"old": 43, "new": 88}