"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classStateError import *

class Test_classStateError_f(unittest.TestCase):
    """
        functional testing class of the ClassStateError

            test scenarios:
                1. ClassStateError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassStateError, ClassStateEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6101,
            "stateName": "isConform",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "state-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 62001,
            "eventType": "classStateError",
            "event": "Invalid state transition on SensorNode",
            "subEvent": "stateTransitionRejected",
            "eventCode": 422,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "ClassStateError",
            "description": "Class state error base instance",
            "extraData": {"reason": "invalid_state"},
            "classId": 91,
            "classLevel": 3,
            "classCode": 0x501,
            "className": "ClassStateError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class state error base class",
            "tags": ["class", "state", "error"],
            "sourceName": "state_validator",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_class_state_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassStateError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStateError"
            assert err.stateName == "isConform"
            assert err.targetId == 42

            targetInstance = MainClass(id=420, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 420
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"newState": "Error", "processed": True}) == True
            assert err.newState == "Error"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"newState": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.newState = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassStateError(**self.baseData)

        try:
            raise err
        except ClassStateError as caughtError:
            assert caughtError.id == 6101
            assert caughtError.stateName == "isConform"
            assert "stateName: isConform" in str(caughtError)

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
        sourceErr = ClassStateError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassStateError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassStateError.__init_from_json__(exportedJson)
        fromBytesErr = ClassStateError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassStateError)
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == sourceErr.stateName
            assert reconstructed.eventType == "classStateError"

        targetErr = ClassStateError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassStateError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassStateError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "True"
        tamperedErr = ClassStateError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassStateError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.newState = "Unknown"
            differences = original.diff(cloneErr)
            assert differences["newState"] == {"old": "False", "new": "Unknown"}