"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *

class Test_invalidClassChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidClassChecksum

            test scenarios:
                1. InvalidClassChecksum tampering detection via verify_instance_checksum() & lifecycle
                2. Exception raising & multiple inheritance catching behavior (InvalidClassChecksum, ClassAccessError, ClassAccessEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7701,
            "expectedChecksum": "a" * 64,
            "actualChecksum": "b" * 64,
            "accessorName": "integrity_guard",
            "accessType": "verify",
            "targetId": 42,
            "targetClassUuid": "invalid-checksum-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 78001,
            "eventType": "classAccessError",
            "event": "Checksum mismatch detected on SensorNode",
            "subEvent": "checksumTampered",
            "eventCode": 422,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "InvalidClassChecksum",
            "description": "Invalid class checksum error notification",
            "extraData": {"source": "network_transfer"},
            "classId": 107,
            "classLevel": 3,
            "classCode": 0x517,
            "className": "InvalidClassChecksum",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Invalid class checksum error class",
            "tags": ["class", "checksum", "invalid", "error"],
            "sourceName": "integrity_guard",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_tampering_detection_and_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = InvalidClassChecksum(**self.baseData)
            node = MainClass(id=580, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            trustedChecksum = node.checksum

            assert err.verify_instance_checksum(node, trustedChecksum) == False

            node.priority = 3
            assert err.verify_instance_checksum(node, trustedChecksum) == True
            assert err.targetId == 580
            assert err.expectedChecksum == trustedChecksum
            assert err.actualChecksum == node.checksum

            assert err.treat() == True
            assert err.processed == True

        assert err.lock() == True
        assert err.verify_instance_checksum(node, "0" * 64) == False
        with self.assertRaises(PermissionError):
            err.expectedChecksum = "0" * 64

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = InvalidClassChecksum(**self.baseData)

        try:
            raise err
        except InvalidClassChecksum as caughtError:
            assert caughtError.id == 7701
            assert caughtError.expectedChecksum == "a" * 64
            assert "expectedChecksum:" in str(caughtError)

        with self.assertRaises(ClassAccessError):
            raise err
        with self.assertRaises(ClassAccessEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = InvalidClassChecksum(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = InvalidClassChecksum.__init_from_dict__(exportedDict)
        fromJsonErr = InvalidClassChecksum.__init_from_json__(exportedJson)
        fromBytesErr = InvalidClassChecksum.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, InvalidClassChecksum)
            assert isinstance(reconstructed, ClassAccessError)
            assert reconstructed.expectedChecksum == sourceErr.expectedChecksum
            assert reconstructed.actualChecksum == sourceErr.actualChecksum

        targetErr = InvalidClassChecksum(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = InvalidClassChecksum(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        tamperedDict = transmittedDict.copy()
        tamperedDict["actualChecksum"] = "f" * 64
        tamperedErr = InvalidClassChecksum(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = InvalidClassChecksum(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.actualChecksum = "c" * 64
            differences = original.diff(cloneErr)
            assert differences["actualChecksum"] == {"old": "b" * 64, "new": "c" * 64}
