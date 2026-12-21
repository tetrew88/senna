"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedDeserializeClass import *

class Test_failedDeserializeClass_f(unittest.TestCase):
    """
        functional testing class of the FailedDeserializeClass

            test scenarios:
                1. FailedDeserializeClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedDeserializeClass, ClassSerializationError, ClassSerializationEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10201,
            "serializationFormat": "bytes",
            "targetId": 42,
            "targetClassUuid": "failed-deser-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 103001,
            "eventType": "classSerializationError",
            "event": "Failed to deserialize SensorNode from bytes",
            "subEvent": "corruptedPayload",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedDeserializeClass",
            "description": "Failed deserialize class error notification",
            "extraData": {"encoding": "utf-8"},
            "classId": 132,
            "classLevel": 2,
            "classCode": 0x542,
            "className": "FailedDeserializeClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed deserialize class error class",
            "tags": ["class", "deserialize", "failed", "error"],
            "sourceName": "deserializer_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_deserialize_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedDeserializeClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classSerializationError"
            assert err.serializationFormat == "bytes"

            targetInstance = MainClass(id=830, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 830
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
        err = FailedDeserializeClass(**self.baseData)

        try:
            raise err
        except FailedDeserializeClass as caughtError:
            assert caughtError.id == 10201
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
        sourceErr = FailedDeserializeClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedDeserializeClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedDeserializeClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedDeserializeClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedDeserializeClass)
            assert isinstance(reconstructed, ClassSerializationError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == "bytes"
            assert reconstructed.eventType == "classSerializationError"

        targetErr = FailedDeserializeClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedDeserializeClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedDeserializeClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "xml"
        tamperedErr = FailedDeserializeClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedDeserializeClass(**self.baseData)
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
