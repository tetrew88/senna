"""extra import"""
import unittest
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *

class Test_failedChangeClassPriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeClassPriority

            test scenarios:
                1. FailedChangeClassPriority lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedChangeClassPriority, ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7101,
            "stateName": "priority",
            "oldState": "0",
            "newState": "3",
            "targetId": 42,
            "targetClassUuid": "failed-priority-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 72001,
            "eventType": "classStateError",
            "event": "Failed to change priority of SensorNode",
            "subEvent": "priorityChangeRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedChangeClassPriority",
            "description": "Failed change class priority error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 101,
            "classLevel": 2,
            "classCode": 0x511,
            "className": "FailedChangeClassPriority",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed change class priority error class",
            "tags": ["class", "priority", "failed", "error"],
            "sourceName": "scheduler",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_change_class_priority_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedChangeClassPriority(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "priority"
            assert err.oldState == "0"
            assert err.newState == "3"

            targetInstance = MainClass(id=520, readOnly=True, priority=0, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 520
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
        err = FailedChangeClassPriority(**self.baseData)

        try:
            raise err
        except FailedChangeClassPriority as caughtError:
            assert caughtError.id == 7101
            assert caughtError.stateName == "priority"
            assert "stateName: priority" in str(caughtError)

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
        sourceErr = FailedChangeClassPriority(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedChangeClassPriority.__init_from_dict__(exportedDict)
        fromJsonErr = FailedChangeClassPriority.__init_from_json__(exportedJson)
        fromBytesErr = FailedChangeClassPriority.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedChangeClassPriority)
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "priority"
            assert reconstructed.eventType == "classStateError"

        targetErr = FailedChangeClassPriority(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedChangeClassPriority(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedChangeClassPriority(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "0"
        tamperedErr = FailedChangeClassPriority(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedChangeClassPriority(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedPriorityChange"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "priorityChangeRejected", "new": "resolvedPriorityChange"}
