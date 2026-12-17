"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedUnlockClass import *

class Test_failedUnlockClass_f(unittest.TestCase):
    """
        functional testing class of the FailedUnlockClass

            test scenarios:
                1. FailedUnlockClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUnlockClass, ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7001,
            "stateName": "readOnly",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "failed-unlock-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 71001,
            "eventType": "classStateError",
            "event": "Failed to unlock SensorNode",
            "subEvent": "unlockRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUnlockClass",
            "description": "Failed unlock class error notification",
            "extraData": {"reason": "already_unlocked"},
            "classId": 100,
            "classLevel": 2,
            "classCode": 0x510,
            "className": "FailedUnlockClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed unlock class error class",
            "tags": ["class", "unlock", "failed", "error"],
            "sourceName": "security_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_unlock_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUnlockClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "readOnly"
            assert err.oldState == "True"
            assert err.newState == "False"

            targetInstance = MainClass(id=510, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert targetInstance.unlock() == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 510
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
        err = FailedUnlockClass(**self.baseData)

        try:
            raise err
        except FailedUnlockClass as caughtError:
            assert caughtError.id == 7001
            assert caughtError.stateName == "readOnly"
            assert "stateName: readOnly" in str(caughtError)

        with self.assertRaises(ClassStateError):
            raise err
        with self.assertRaises(ClassStateEvent):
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
        sourceErr = FailedUnlockClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUnlockClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUnlockClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedUnlockClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUnlockClass)
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "readOnly"
            assert reconstructed.eventType == "classStateError"

        targetErr = FailedUnlockClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUnlockClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUnlockClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "True"
        tamperedErr = FailedUnlockClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUnlockClass(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedUnlock"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "unlockRejected", "new": "resolvedUnlock"}
