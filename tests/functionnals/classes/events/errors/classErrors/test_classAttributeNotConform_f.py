"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *

class Test_classAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the ClassAttributeNotConform

            test scenarios:
                1. ClassAttributeNotConform lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ClassAttributeNotConform, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9901,
            "attributeName": "priority",
            "expectedType": "int",
            "targetId": 42,
            "targetClassUuid": "attr-not-conform-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 100001,
            "eventType": "classError",
            "event": "Attribute priority on SensorNode is not conform (expected int)",
            "subEvent": "typeValidationFailed",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassAttributeNotConform",
            "description": "Class attribute not conform error notification",
            "extraData": {"receivedValue": "high"},
            "classId": 129,
            "classLevel": 2,
            "classCode": 0x539,
            "className": "ClassAttributeNotConform",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class attribute not conform error class",
            "tags": ["class", "attribute", "conformity", "error"],
            "sourceName": "schema_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_attribute_not_conform_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ClassAttributeNotConform(**self.baseData)
            assert err.isConform == True
            assert err.attributeName == "priority"
            assert err.expectedType == "int"

            targetInstance = MainClass(id=800, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 800
            assert err.targetClassUuid == targetInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"attributeName": "timeToLive", "expectedType": "int", "processed": True}) == True
            assert err.attributeName == "timeToLive"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"attributeName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.attributeName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ClassAttributeNotConform(**self.baseData)

        try:
            raise err
        except ClassAttributeNotConform as caughtError:
            assert caughtError.id == 9901
            assert caughtError.attributeName == "priority"
            assert "attributeName: priority" in str(caughtError)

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
        sourceErr = ClassAttributeNotConform(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ClassAttributeNotConform.__init_from_dict__(exportedDict)
        fromJsonErr = ClassAttributeNotConform.__init_from_json__(exportedJson)
        fromBytesErr = ClassAttributeNotConform.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ClassAttributeNotConform)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.attributeName == "priority"
            assert reconstructed.expectedType == "int"

        targetErr = ClassAttributeNotConform(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ClassAttributeNotConform(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ClassAttributeNotConform(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["attributeName"] = "forgedAttr"
        tamperedErr = ClassAttributeNotConform(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassAttributeNotConform(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.expectedType = "float"
            differences = original.diff(cloneErr)
            assert differences["expectedType"] == {"old": "int", "new": "float"}