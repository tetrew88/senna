"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *

class Test_classAccessError_f(unittest.TestCase):
    """
        functional testing class of the ClassAccessError

            test scenarios:
                1. ClassAccessError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassAccessError, ClassAccessEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7601,
            "accessorName": "external_auditor",
            "accessType": "inspect",
            "targetId": 42,
            "targetClassUuid": "access-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 77001,
            "eventType": "classAccessError",
            "event": "Unauthorized access attempt on SensorNode",
            "subEvent": "accessDenied",
            "eventCode": 403,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassAccessError",
            "description": "Class access error notification",
            "extraData": {"reason": "insufficient_privileges"},
            "classId": 106,
            "classLevel": 2,
            "classCode": 0x516,
            "className": "ClassAccessError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class access error class",
            "tags": ["class", "access", "error"],
            "sourceName": "access_control",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_access_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassAccessError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classAccessError"
            assert err.accessorName == "external_auditor"
            assert err.accessType == "inspect"

            targetInstance = MainClass(id=570, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 570
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"accessType": "verify", "processed": True}) == True
            assert err.accessType == "verify"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.accessorName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassAccessError(**self.baseData)

        try:
            raise err
        except ClassAccessError as caughtError:
            assert caughtError.id == 7601
            assert caughtError.accessorName == "external_auditor"
            assert "accessorName: external_auditor" in str(caughtError)

        with self.assertRaises(ClassAccessEvent):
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
        sourceErr = ClassAccessError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassAccessError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassAccessError.__init_from_json__(exportedJson)
        fromBytesErr = ClassAccessError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassAccessError)
            assert isinstance(reconstructed, ClassAccessEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "external_auditor"
            assert reconstructed.eventType == "classAccessError"

        targetErr = ClassAccessError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassAccessError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassAccessError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_auditor"
        tamperedErr = ClassAccessError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassAccessError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.accessType = "read"
            differences = original.diff(cloneErr)
            assert differences["accessType"] == {"old": "inspect", "new": "read"}