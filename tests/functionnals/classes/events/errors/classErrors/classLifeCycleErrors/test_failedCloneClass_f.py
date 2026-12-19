"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCloneClass import *

class Test_failedCloneClass_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneClass

            test scenarios:
                1. FailedCloneClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedCloneClass, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9101,
            "targetId": 42,
            "targetClassUuid": "failed-clone-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 92001,
            "eventType": "classLifeCycleError",
            "event": "Failed to clone SensorNode instance",
            "subEvent": "cloneAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedCloneClass",
            "description": "Failed clone class error notification",
            "extraData": {"reason": "non_conform_source"},
            "classId": 121,
            "classLevel": 2,
            "classCode": 0x531,
            "className": "FailedCloneClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed clone class error class",
            "tags": ["class", "clone", "failed", "error"],
            "sourceName": "clone_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_clone_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedCloneClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classLifeCycleError"
            assert err.targetId == 42

            targetInstance = MainClass(id=720, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 720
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
        err = FailedCloneClass(**self.baseData)

        try:
            raise err
        except FailedCloneClass as caughtError:
            assert caughtError.id == 9101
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
        sourceErr = FailedCloneClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedCloneClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedCloneClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedCloneClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedCloneClass)
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "classLifeCycleError"

        targetErr = FailedCloneClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedCloneClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedCloneClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = FailedCloneClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedCloneClass(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedCloning"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "cloneAborted", "new": "resolvedCloning"}
