"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classError import *

class Test_classError_f(unittest.TestCase):
    """
        functional testing class of the ClassError

            test scenarios:
                1. ClassError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6001,
            "targetId": 42,
            "targetClassUuid": "error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 61001,
            "eventType": "classError",
            "event": "Critical failure on SensorNode",
            "subEvent": "internalFailure",
            "eventCode": 500,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "ClassError",
            "description": "Base class error instance",
            "extraData": {"reason": "corrupted_state"},
            "classId": 90,
            "classLevel": 3,
            "classCode": 0x500,
            "className": "ClassError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class error base class",
            "tags": ["class", "error", "critical"],
            "sourceName": "error_handler",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_class_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classError"
            assert err.targetId == 42

            targetInstance = MainClass(id=410, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 410
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetClassName == "ThermostatDevice"

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "escalatedFailure", "processed": True}) == True
            assert err.subEvent == "escalatedFailure"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassError(**self.baseData)

        try:
            raise err
        except ClassError as caughtError:
            assert caughtError.id == 6001
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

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
        sourceErr = ClassError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassError.__init_from_json__(exportedJson)
        fromBytesErr = ClassError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == sourceErr.targetId
            assert reconstructed.eventType == "classError"

        targetErr = ClassError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedErr = ClassError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedError"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "internalFailure", "new": "resolvedError"}