"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classExpiredError import *

class Test_classExpiredError_f(unittest.TestCase):
    """
        functional testing class of the ClassExpiredError

            test scenarios:
                1. ClassExpiredError lifecycle & target binding via set_target_from_instance() on an expired instance
                2. Exception raising & multiple inheritance catching behavior (ClassExpiredError, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8601,
            "targetId": 42,
            "targetClassUuid": "expired-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 87001,
            "eventType": "classLifeCycleError",
            "event": "Operation rejected because SensorNode is expired",
            "subEvent": "ttlExceeded",
            "eventCode": 410,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassExpiredError",
            "description": "Class expired error notification",
            "extraData": {"timeToLive": 10},
            "classId": 116,
            "classLevel": 2,
            "classCode": 0x526,
            "className": "ClassExpiredError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class expired error class",
            "tags": ["class", "expired", "error"],
            "sourceName": "ttl_watchdog",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_expired_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassExpiredError(**self.baseData)
            targetInstance = MainClass(id=670, readOnly=False, timeToLive=10, className="ThermostatDevice", classId=22, classCode=0x220)
            assert targetInstance.isExpired == False

        with freeze_time("2026-01-01 10:00:15"):
            assert targetInstance.isExpired == True
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 670
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "expiredPurged", "processed": True}) == True
            assert err.subEvent == "expiredPurged"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassExpiredError(**self.baseData)

        try:
            raise err
        except ClassExpiredError as caughtError:
            assert caughtError.id == 8601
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
        sourceErr = ClassExpiredError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassExpiredError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassExpiredError.__init_from_json__(exportedJson)
        fromBytesErr = ClassExpiredError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassExpiredError)
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "classLifeCycleError"

        targetErr = ClassExpiredError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassExpiredError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassExpiredError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = ClassExpiredError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassExpiredError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "ttlRenewed"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "ttlExceeded", "new": "ttlRenewed"}
