"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassDiff import *

class Test_failedCheckClassDiff_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckClassDiff

            test scenarios:
                1. FailedCheckClassDiff lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedCheckClassDiff, ClassComparisonError, ClassComparisonEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8201,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorNodeBackup",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
            "targetId": 42,
            "targetClassUuid": "failed-diff-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 83001,
            "eventType": "classComparisonError",
            "event": "Failed to compute diff between SensorNode and SensorNodeBackup",
            "subEvent": "diffComputationAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedCheckClassDiff",
            "description": "Failed check class diff error notification",
            "extraData": {"reason": "non_conform_target"},
            "classId": 112,
            "classLevel": 2,
            "classCode": 0x522,
            "className": "FailedCheckClassDiff",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed check class diff error class",
            "tags": ["class", "diff", "failed", "error"],
            "sourceName": "diff_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_check_class_diff_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedCheckClassDiff(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classComparisonError"
            assert err.comparedId == 99

            primaryInstance = MainClass(id=630, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            secondaryInstance = MainClass(id=631, readOnly=False, className="ThermostatBackup", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 630
            assert err.comparedId == 631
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
        err = FailedCheckClassDiff(**self.baseData)

        try:
            raise err
        except FailedCheckClassDiff as caughtError:
            assert caughtError.id == 8201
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
        sourceErr = FailedCheckClassDiff(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedCheckClassDiff.__init_from_dict__(exportedDict)
        fromJsonErr = FailedCheckClassDiff.__init_from_json__(exportedJson)
        fromBytesErr = FailedCheckClassDiff.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedCheckClassDiff)
            assert isinstance(reconstructed, ClassComparisonError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "classComparisonError"

        targetErr = FailedCheckClassDiff(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedCheckClassDiff(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedCheckClassDiff(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = FailedCheckClassDiff(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedCheckClassDiff(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedDiffCheck"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "diffComputationAborted", "new": "resolvedDiffCheck"}
