"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedSerializeClass import *

class Test_failedSerializeClass_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeClass

            test scenarios:
                1. FailedSerializeClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedSerializeClass, ClassSerializationError, ClassSerializationEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10101,
            "serializationFormat": "bytes",
            "targetId": 42,
            "targetClassUuid": "failed-ser-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 102001,
            "eventType": "classSerializationError",
            "event": "Failed to serialize SensorNode to bytes",
            "subEvent": "encodingFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedSerializeClass",
            "description": "Failed serialize class error notification",
            "extraData": {"encoding": "utf-8"},
            "classId": 131,
            "classLevel": 2,
            "classCode": 0x541,
            "className": "FailedSerializeClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed serialize class error class",
            "tags": ["class", "serialize", "failed", "error"],
            "sourceName": "serializer_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_serialize_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedSerializeClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classSerializationError"
            assert err.serializationFormat == "bytes"

            targetInstance = MainClass(id=820, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 820
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"serializationFormat": "json", "processed": True}) == True
            assert err.serializationFormat == "json"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"serializationFormat": "dict"}) == False
        with self.assertRaises(PermissionError):
            err.serializationFormat = "dict"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedSerializeClass(**self.baseData)

        try:
            raise err
        except FailedSerializeClass as caughtError:
            assert caughtError.id == 10101
            assert caughtError.serializationFormat == "bytes"
            assert "serializationFormat: bytes" in str(caughtError)

        with self.assertRaises(ClassSerializationError):
            raise err
        with self.assertRaises(ClassSerializationEvent):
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
        sourceErr = FailedSerializeClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedSerializeClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedSerializeClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedSerializeClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedSerializeClass)
            assert isinstance(reconstructed, ClassSerializationError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == "bytes"
            assert reconstructed.eventType == "classSerializationError"

        targetErr = FailedSerializeClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedSerializeClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedSerializeClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "xml"
        tamperedErr = FailedSerializeClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedSerializeClass(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.serializationFormat = "dict"
            differences = original.diff(cloneErr)
            assert differences["serializationFormat"] == {"old": "bytes", "new": "dict"}
