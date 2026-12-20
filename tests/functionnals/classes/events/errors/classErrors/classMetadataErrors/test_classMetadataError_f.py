"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.classMetadataError import *

class Test_classMetadataError_f(unittest.TestCase):
    """
        functional testing class of the ClassMetadataError

            test scenarios:
                1. ClassMetadataError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassMetadataError, ClassMetadataEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9401,
            "metadataField": "extraData",
            "modifiedKeys": ["zone", "sensorMode"],
            "targetId": 42,
            "targetClassUuid": "metadata-error-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 95001,
            "eventType": "classMetadataError",
            "event": "Metadata update error on SensorNode",
            "subEvent": "metadataUpdateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassMetadataError",
            "description": "Class metadata error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 124,
            "classLevel": 2,
            "classCode": 0x534,
            "className": "ClassMetadataError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class metadata error class",
            "tags": ["class", "metadata", "error"],
            "sourceName": "metadata_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_metadata_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassMetadataError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classMetadataError"
            assert err.metadataField == "extraData"
            assert err.modifiedKeys == ["zone", "sensorMode"]

            targetInstance = MainClass(id=750, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 750
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"metadataField": "description", "modifiedKeys": ["description"], "processed": True}) == True
            assert err.metadataField == "description"
            assert err.modifiedKeys == ["description"]
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.metadataField = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassMetadataError(**self.baseData)

        try:
            raise err
        except ClassMetadataError as caughtError:
            assert caughtError.id == 9401
            assert caughtError.metadataField == "extraData"
            assert "metadataField: extraData" in str(caughtError)

        with self.assertRaises(ClassMetadataEvent):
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
        sourceErr = ClassMetadataError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassMetadataError.__init_from_dict__(exportedDict)
        fromJsonErr = ClassMetadataError.__init_from_json__(exportedJson)
        fromBytesErr = ClassMetadataError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassMetadataError)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "extraData"
            assert reconstructed.eventType == "classMetadataError"

        targetErr = ClassMetadataError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassMetadataError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassMetadataError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "forgedField"
        tamperedErr = ClassMetadataError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassMetadataError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.metadataField = "sourceName"
            differences = original.diff(cloneErr)
            assert differences["metadataField"] == {"old": "extraData", "new": "sourceName"}
