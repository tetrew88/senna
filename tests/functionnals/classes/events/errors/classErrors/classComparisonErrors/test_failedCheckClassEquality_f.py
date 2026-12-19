"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassEquality import *

class Test_failedCheckClassEquality_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckClassEquality

            test scenarios:
                1. FailedCheckClassEquality lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedCheckClassEquality, ClassComparisonError, ClassComparisonEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8301,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorNodeBackup",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
            "targetId": 42,
            "targetClassUuid": "failed-equality-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 84001,
            "eventType": "classComparisonError",
            "event": "Failed to check equality between SensorNode and SensorNodeBackup",
            "subEvent": "equalityCheckAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedCheckClassEquality",
            "description": "Failed check class equality error notification",
            "extraData": {"reason": "non_conform_compared"},
            "classId": 113,
            "classLevel": 2,
            "classCode": 0x523,
            "className": "FailedCheckClassEquality",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed check class equality error class",
            "tags": ["class", "equality", "failed", "error"],
            "sourceName": "equality_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_check_class_equality_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedCheckClassEquality(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classComparisonError"
            assert err.comparedId == 99

            primaryInstance = MainClass(id=640, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            secondaryInstance = MainClass(id=641, readOnly=False, className="ThermostatBackup", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 640
            assert err.comparedId == 641
            assert err.comparedClassUuid == secondaryInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "retryScheduled", "processed": True}) == True
            assert err.subEvent == "retryScheduled"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_compared_from_instance(secondaryInstance) == False
        assert err.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            err.comparedId = 999

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedCheckClassEquality(**self.baseData)

        try:
            raise err
        except FailedCheckClassEquality as caughtError:
            assert caughtError.id == 8301
            assert caughtError.comparedId == 99
            assert "comparedId: 99" in str(caughtError)

        with self.assertRaises(ClassComparisonError):
            raise err
        with self.assertRaises(ClassComparisonEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(ClassEvent):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Event):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = FailedCheckClassEquality(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedCheckClassEquality.__init_from_dict__(exportedDict)
        fromJsonErr = FailedCheckClassEquality.__init_from_json__(exportedJson)
        fromBytesErr = FailedCheckClassEquality.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedCheckClassEquality)
            assert isinstance(reconstructed, ClassComparisonError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "classComparisonError"

        targetErr = FailedCheckClassEquality(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedCheckClassEquality(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedCheckClassEquality(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = FailedCheckClassEquality(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedCheckClassEquality(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedEqualityCheck"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "equalityCheckAborted", "new": "resolvedEqualityCheck"}