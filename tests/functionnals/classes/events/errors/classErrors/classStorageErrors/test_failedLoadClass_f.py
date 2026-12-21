"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedLoadClass import *

class Test_failedLoadClass_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadClass

            test scenarios:
                1. FailedLoadClass lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedLoadClass, ClassStorageError, ClassStorageEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10701,
            "storageName": "local_sqlite",
            "storageAction": "load",
            "targetId": 42,
            "targetClassUuid": "failed-load-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 108001,
            "eventType": "classStorageError",
            "event": "Failed to load SensorNode from local_sqlite",
            "subEvent": "recordNotFound",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedLoadClass",
            "description": "Failed load class error notification",
            "extraData": {"backend": "sqlite"},
            "classId": 137,
            "classLevel": 2,
            "classCode": 0x547,
            "className": "FailedLoadClass",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed load class error class",
            "tags": ["class", "load", "failed", "error"],
            "sourceName": "persistence_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_load_class_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedLoadClass(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "classStorageError"
            assert err.storageName == "local_sqlite"
            assert err.storageAction == "load"

            targetInstance = MainClass(id=880, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 880
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"storageName": "backup_sqlite", "processed": True}) == True
            assert err.storageName == "backup_sqlite"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"storageName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.storageName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedLoadClass(**self.baseData)

        try:
            raise err
        except FailedLoadClass as caughtError:
            assert caughtError.id == 10701
            assert caughtError.storageName == "local_sqlite"
            assert "storageName: local_sqlite" in str(caughtError)

        with self.assertRaises(ClassStorageError):
            raise err
        with self.assertRaises(ClassStorageEvent):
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
        sourceErr = FailedLoadClass(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedLoadClass.__init_from_dict__(exportedDict)
        fromJsonErr = FailedLoadClass.__init_from_json__(exportedJson)
        fromBytesErr = FailedLoadClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedLoadClass)
            assert isinstance(reconstructed, ClassStorageError)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == "local_sqlite"
            assert reconstructed.eventType == "classStorageError"

        targetErr = FailedLoadClass(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedLoadClass(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedLoadClass(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "forged_storage"
        tamperedErr = FailedLoadClass(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedLoadClass(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.storageName = "remote_s3"
            differences = original.diff(cloneErr)
            assert differences["storageName"] == {"old": "local_sqlite", "new": "remote_s3"}
