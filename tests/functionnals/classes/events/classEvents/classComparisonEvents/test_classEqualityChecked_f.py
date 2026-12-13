"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classEqualityChecked import *

class Test_classEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the ClassEqualityChecked

            test scenarios:
                1. ClassEqualityChecked lifecycle & automated equality check via check_equality()
                2. Exception raising & hierarchical catching behavior (ClassEqualityChecked, ClassComparisonEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3301,
            "isEqual": False,
            "comparedId": 43,
            "comparedClassUuid": "compared-eq-uuid-5678",
            "comparedClassName": "SensorNode",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetId": 42,
            "targetClassUuid": "primary-eq-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 34001,
            "eventType": "classComparisonEvent",
            "event": "Sensor node equality checked",
            "subEvent": "equalityVerified",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassEqualityChecked",
            "description": "Class equality check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 57,
            "classLevel": 1,
            "classCode": 0x328,
            "className": "ClassEqualityChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class equality checked event class",
            "tags": ["class", "equality", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_equality_checked_lifecycle_and_check_equality(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassEqualityChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = MainClass(id=80, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.check_equality(instA, instB) == True
            assert evt.isEqual == True
            assert evt.targetId == 80
            assert evt.comparedId == 80

            instB.priority = 3
            assert evt.check_equality(instA, instB) == True
            assert evt.isEqual == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.check_equality(instA, instB) == False
        with self.assertRaises(PermissionError):
            evt.isEqual = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassEqualityChecked(**self.baseData)

        try:
            raise evt
        except ClassEqualityChecked as caughtEvent:
            assert caughtEvent.id == 3301
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(ClassComparisonEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassEqualityChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassEqualityChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassEqualityChecked.__init_from_json__(exportedJson)
        fromBytesEvt = ClassEqualityChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassEqualityChecked)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = ClassEqualityChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassEqualityChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassEqualityChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = ClassEqualityChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassEqualityChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isEqual = True
            differences = original.diff(cloneEvt)
            assert differences["isEqual"] == {"old": False, "new": True}