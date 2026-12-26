"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAttributeNotConform import *

class Test_eventAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the EventAttributeNotConform

            test scenarios:
                1. EventAttributeNotConform lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (EventAttributeNotConform, ClassAttributeNotConform, EventError, EventEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9901,
            "attributeName": "priority",
            "expectedType": "int",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "attr-not-conform-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 100001,
            "eventType": "eventError",
            "event": "Attribute priority on SensorEvent is not conform (expected int)",
            "subEvent": "typeValidationFailed",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "EventAttributeNotConform",
            "description": "Event attribute not conform error notification",
            "extraData": {"receivedValue": "high"},
            "classId": 129,
            "classLevel": 2,
            "classCode": 0x539,
            "className": "EventAttributeNotConform",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event attribute not conform error class",
            "tags": ["event", "attribute", "conformity", "error"],
            "sourceName": "schema_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_event_attribute_not_conform_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = EventAttributeNotConform(**self.baseData)
            assert err.isConform == True
            assert err.attributeName == "priority"
            assert err.expectedType == "int"

            targetInstance = Event(id=800, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 800
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetEventId == 505
            assert err.targetEventType == "systemEvent"
            assert err.targetEventName == "system ready"
            assert err.targetEventCode == 202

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
        err = EventAttributeNotConform(**self.baseData)

        try:
            raise err
        except EventAttributeNotConform as caughtError:
            assert caughtError.id == 9901
            assert caughtError.attributeName == "priority"
            assert "attributeName: priority" in str(caughtError)

        with self.assertRaises(ClassAttributeNotConform):
            raise err
        with self.assertRaises(EventError):
            raise err
        with self.assertRaises(EventEvent):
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
        sourceErr = EventAttributeNotConform(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = EventAttributeNotConform.__init_from_dict__(exportedDict)
        fromJsonErr = EventAttributeNotConform.__init_from_json__(exportedJson)
        fromBytesErr = EventAttributeNotConform.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, EventAttributeNotConform)
            assert isinstance(reconstructed, ClassAttributeNotConform)
            assert isinstance(reconstructed, EventError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.attributeName == "priority"
            assert reconstructed.expectedType == "int"

        targetErr = EventAttributeNotConform(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = EventAttributeNotConform(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = EventAttributeNotConform(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["attributeName"] = "forgedAttr"
        tamperedErr = EventAttributeNotConform(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventAttributeNotConform(**self.baseData)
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


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventError_identity",
            event="event attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventAttributeNotConform_identity",
            description="instance of event attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event attribute not conform error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = EventAttributeNotConform.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventAttributeNotConform.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventAttributeNotConform(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
