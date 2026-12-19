"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedResetClassTimeToLive import *

class Test_failedResetClassTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetClassTimeToLive

            test scenarios:
                1. FailedResetClassTimeToLive lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedResetClassTimeToLive, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9301,
            "targetId": 42,
            "targetClassUuid": "failed-reset-ttl-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 94001,
            "eventType": "classLifeCycleError",
            "event": "Failed to reset timeToLive on SensorNode",
            "subEvent": "ttlResetRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedResetClassTimeToLive",
            "description": "Failed reset class time to live error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 123,
            "classLevel": 2,
            "classCode": 0x533,
            "className": "FailedResetClassTimeToLive",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed reset class time to live error class",
            "tags": ["class", "ttl", "reset", "failed", "error"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_reset_class_ttl_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedResetClassTimeToLive(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classLifeCycleError"
            assert err.targetId == 42

            targetInstance = MainClass(id=740, readOnly=True, timeToLive=60, className="ThermostatDevice", classId=22, classCode=0x220)
            assert targetInstance.reset_timeToLive() == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 740
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "retryScheduled", "processed": True}) == True
            assert err.subEvent == "retryScheduled"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedResetClassTimeToLive(**self.baseData)

        try:
            raise err
        except FailedResetClassTimeToLive as caughtError:
            assert caughtError.id == 9301
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

        with self.assertRaises(ClassLifeCycleError):
            raise err
        with self.assertRaises(ClassLifeCycleEvent):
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
        sourceErr = FailedResetClassTimeToLive(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedResetClassTimeToLive.__init_from_dict__(exportedDict)
        fromJsonErr = FailedResetClassTimeToLive.__init_from_json__(exportedJson)
        fromBytesErr = FailedResetClassTimeToLive.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedResetClassTimeToLive)
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "classLifeCycleError"

        targetErr = FailedResetClassTimeToLive(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedResetClassTimeToLive(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedResetClassTimeToLive(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = FailedResetClassTimeToLive(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedResetClassTimeToLive(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTtlReset"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "ttlResetRejected", "new": "resolvedTtlReset"}
