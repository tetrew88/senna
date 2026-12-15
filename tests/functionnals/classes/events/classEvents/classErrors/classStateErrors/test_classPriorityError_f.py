"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classPriorityError import *

class Test_classPriorityError_f(unittest.TestCase):
    """
        functional testing class of the ClassPriorityError

            test scenarios:
                1. ClassPriorityError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassPriorityError, ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6601,
            "stateName": "priority",
            "oldState": "0",
            "newState": "3",
            "targetId": 42,
            "targetClassUuid": "priority-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 67001,
            "eventType": "classStateError",
            "event": "Insufficient priority level on SensorNode",
            "subEvent": "priorityThresholdDenied",
            "eventCode": 403,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassPriorityError",
            "description": "Class priority error notification",
            "extraData": {"requiredPriority": 3},
            "classId": 96,
            "classLevel": 2,
            "classCode": 0x506,
            "className": "ClassPriorityError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class priority error class",
            "tags": ["class", "priority", "error"],
            "sourceName": "scheduler",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_priority_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassPriorityError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "priority"
            assert err.oldState == "0"
            assert err.newState == "3"

            targetInstance = MainClass(id=470, readOnly=False, priority=1, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 470
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"oldState": "1", "processed": True}) == True
            assert err.oldState == "1"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"oldState": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.oldState = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassPriorityError(**self.baseData)

        try:
            raise err
        except ClassPriorityError as caughtError:
            assert caughtError.id == 6601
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
        sourceErr = ClassPriorityError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassPriorityError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassPriorityError.__init_from_json__(exportedJson)
        fromBytesErr = ClassPriorityError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassPriorityError)
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "priority"
            assert reconstructed.eventType == "classStateError"

        targetErr = ClassPriorityError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassPriorityError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassPriorityError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "0"
        tamperedErr = ClassPriorityError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassPriorityError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.newState = "2"
            differences = original.diff(cloneErr)
            assert differences["newState"] == {"old": "3", "new": "2"}