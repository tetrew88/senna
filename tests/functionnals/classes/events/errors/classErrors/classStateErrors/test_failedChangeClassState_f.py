"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassState import *

class Test_failedChangeClassState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeClassState

            test scenarios:
                1. FailedChangeClassState lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedChangeClassState, ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7401,
            "stateName": "isActive",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "failed-state-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 75001,
            "eventType": "classStateError",
            "event": "Failed to change state of SensorNode",
            "subEvent": "stateTransitionRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedChangeClassState",
            "description": "Failed change class state error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 104,
            "classLevel": 2,
            "classCode": 0x514,
            "className": "FailedChangeClassState",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed change class state error class",
            "tags": ["class", "state", "failed", "error"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_change_class_state_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedChangeClassState(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "isActive"
            assert err.oldState == "True"
            assert err.newState == "False"

            targetInstance = MainClass(id=550, readOnly=True, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 550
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
        err = FailedChangeClassState(**self.baseData)

        try:
            raise err
        except FailedChangeClassState as caughtError:
            assert caughtError.id == 7401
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
        sourceErr = FailedChangeClassState(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedChangeClassState.__init_from_dict__(exportedDict)
        fromJsonErr = FailedChangeClassState.__init_from_json__(exportedJson)
        fromBytesErr = FailedChangeClassState.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedChangeClassState)
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isActive"
            assert reconstructed.eventType == "classStateError"

        targetErr = FailedChangeClassState(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedChangeClassState(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedChangeClassState(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "True"
        tamperedErr = FailedChangeClassState(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedChangeClassState(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedStateChange"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "stateTransitionRejected", "new": "resolvedStateChange"}
