"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *

class Test_classAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the ClassAccessDenied

            test scenarios:
                1. ClassAccessDenied lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassAccessDenied, ClassAccessError, ClassAccessEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7901,
            "accessorName": "guest_worker",
            "accessType": "read",
            "targetId": 42,
            "targetClassUuid": "access-denied-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 80001,
            "eventType": "classAccessError",
            "event": "Access denied to SensorNode",
            "subEvent": "permissionRejected",
            "eventCode": 403,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "ClassAccessDenied",
            "description": "Class access denied error notification",
            "extraData": {"requiredRole": "admin"},
            "classId": 109,
            "classLevel": 3,
            "classCode": 0x519,
            "className": "ClassAccessDenied",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class access denied error class",
            "tags": ["class", "access", "denied", "error"],
            "sourceName": "acl_guard",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_class_access_denied_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassAccessDenied(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classAccessError"
            assert err.accessorName == "guest_worker"
            assert err.accessType == "read"

            targetInstance = MainClass(id=600, readOnly=True, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 600
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "securityAlertRaised", "processed": True}) == True
            assert err.subEvent == "securityAlertRaised"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.accessorName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassAccessDenied(**self.baseData)

        try:
            raise err
        except ClassAccessDenied as caughtError:
            assert caughtError.id == 7901
            assert caughtError.accessorName == "guest_worker"
            assert "accessorName: guest_worker" in str(caughtError)

        with self.assertRaises(ClassAccessError):
            raise err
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
        sourceErr = ClassAccessDenied(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassAccessDenied.__init_from_dict__(exportedDict)
        fromJsonErr = ClassAccessDenied.__init_from_json__(exportedJson)
        fromBytesErr = ClassAccessDenied.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassAccessDenied)
            assert isinstance(reconstructed, ClassAccessError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "guest_worker"
            assert reconstructed.eventType == "classAccessError"

        targetErr = ClassAccessDenied(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassAccessDenied(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassAccessDenied(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_worker"
        tamperedErr = ClassAccessDenied(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassAccessDenied(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "accessGrantedAfterReview"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "permissionRejected", "new": "accessGrantedAfterReview"}