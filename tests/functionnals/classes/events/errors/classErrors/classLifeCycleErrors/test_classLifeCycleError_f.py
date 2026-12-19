"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classLifeCycleError import *

class Test_classLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the ClassLifeCycleError

            test scenarios:
                1. ClassLifeCycleError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8501,
            "targetId": 42,
            "targetClassUuid": "lifecycle-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 86001,
            "eventType": "classLifeCycleError",
            "event": "Life cycle error on SensorNode",
            "subEvent": "lifeCycleAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassLifeCycleError",
            "description": "Class life cycle error notification",
            "extraData": {"phase": "update"},
            "classId": 115,
            "classLevel": 2,
            "classCode": 0x525,
            "className": "ClassLifeCycleError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class life cycle error class",
            "tags": ["class", "lifecycle", "error"],
            "sourceName": "lifecycle_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_lifecycle_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassLifeCycleError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classLifeCycleError"
            assert err.targetId == 42

            targetInstance = MainClass(id=660, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 660
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "escalatedLifeCycleError", "processed": True}) == True
            assert err.subEvent == "escalatedLifeCycleError"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassLifeCycleError(**self.baseData)

        try:
            raise err
        except ClassLifeCycleError as caughtError:
            assert caughtError.id == 8501
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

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
        sourceErr = ClassLifeCycleError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassLifeCycleError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassLifeCycleError.__init_from_json__(exportedJson)
        fromBytesErr = ClassLifeCycleError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "classLifeCycleError"

        targetErr = ClassLifeCycleError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassLifeCycleError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassLifeCycleError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = ClassLifeCycleError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassLifeCycleError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedLifeCycle"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "lifeCycleAborted", "new": "resolvedLifeCycle"}
