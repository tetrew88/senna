"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedDisableClass import *

class Test_failedDisableClass_f(unittest.TestCase):
    """
        functional testing class of the FailedDisableClass

            test scenarios:
                1. FailedDisableClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedDisableClass, ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6801,
            "stateName": "isActive",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "failed-disable-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 69001,
            "eventType": "classStateError",
            "event": "Failed to disable SensorNode",
            "subEvent": "disableRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedDisableClass",
            "description": "Failed disable class error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 98,
            "classLevel": 2,
            "classCode": 0x508,
            "className": "FailedDisableClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed disable class error class",
            "tags": ["class", "disable", "failed", "error"],
            "sourceName": "lifecycle_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_disable_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedDisableClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "isActive"
            assert err.oldState == "True"
            assert err.newState == "False"

            targetInstance = MainClass(id=490, readOnly=True, isActive=True, className="ThermostatDevice", classId=22, classCode=0x220)
            assert targetInstance.disable() == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 490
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
        err = FailedDisableClass(**self.baseData)

        try:
            raise err
        except FailedDisableClass as caughtError:
            assert caughtError.id == 6801
            assert caughtError.stateName == "isActive"
            assert "stateName: isActive" in str(caughtError)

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
        sourceErr = FailedDisableClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedDisableClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedDisableClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedDisableClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedDisableClass)
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isActive"
            assert reconstructed.eventType == "classStateError"

        targetErr = FailedDisableClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedDisableClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedDisableClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["oldState"] = "False"
        tamperedErr = FailedDisableClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedDisableClass(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedDeactivation"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "disableRejected", "new": "resolvedDeactivation"}
