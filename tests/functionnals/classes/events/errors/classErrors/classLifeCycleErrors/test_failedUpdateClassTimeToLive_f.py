"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClassTimeToLive import *

class Test_failedUpdateClassTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassTimeToLive

            test scenarios:
                1. FailedUpdateClassTimeToLive lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUpdateClassTimeToLive, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9201,
            "targetId": 42,
            "targetClassUuid": "failed-update-ttl-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 93001,
            "eventType": "classLifeCycleError",
            "event": "Failed to update timeToLive on SensorNode",
            "subEvent": "ttlUpdateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUpdateClassTimeToLive",
            "description": "Failed update class time to live error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 122,
            "classLevel": 2,
            "classCode": 0x532,
            "className": "FailedUpdateClassTimeToLive",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed update class time to live error class",
            "tags": ["class", "ttl", "update", "failed", "error"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_update_class_ttl_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUpdateClassTimeToLive(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classLifeCycleError"
            assert err.targetId == 42

            targetInstance = MainClass(id=730, readOnly=True, timeToLive=60, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 730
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
        err = FailedUpdateClassTimeToLive(**self.baseData)

        try:
            raise err
        except FailedUpdateClassTimeToLive as caughtError:
            assert caughtError.id == 9201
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
        sourceErr = FailedUpdateClassTimeToLive(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUpdateClassTimeToLive.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUpdateClassTimeToLive.__init_from_json__(exportedJson)
        fromBytesErr = FailedUpdateClassTimeToLive.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUpdateClassTimeToLive)
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "classLifeCycleError"

        targetErr = FailedUpdateClassTimeToLive(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUpdateClassTimeToLive(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUpdateClassTimeToLive(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = FailedUpdateClassTimeToLive(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUpdateClassTimeToLive(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTtlUpdate"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "ttlUpdateRejected", "new": "resolvedTtlUpdate"}
