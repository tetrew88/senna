"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.incompatibleEventComparison import *

class Test_incompatibleEventComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleEventComparison

            test scenarios:
                1. IncompatibleEventComparison lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (IncompatibleEventComparison, EventComparisonError, ClassComparisonError, ClassComparisonEvent, ClassError, EventError, EventEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8401,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "NetworkPacket",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "incompatible-comparison-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 85001,
            "eventType": "eventComparisonError",
            "event": "Incompatible comparison between SensorEvent and NetworkPacket",
            "subEvent": "classTypeMismatch",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "IncompatibleEventComparison",
            "description": "Incompatible event comparison error notification",
            "extraData": {"expectedEvent": "SensorEvent", "receivedEvent": "NetworkPacket"},
            "classId": 114,
            "classLevel": 2,
            "classCode": 0x524,
            "className": "IncompatibleEventComparison",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Incompatible event comparison error class",
            "tags": ["event", "comparison", "incompatible", "error"],
            "sourceName": "type_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_incompatible_event_comparison_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = IncompatibleEventComparison(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "eventComparisonError"
            assert err.comparedId == 99

            primaryInstance = Event(id=650, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            secondaryInstance = Event(id=651, readOnly=False, className="LogEvent", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.targetEventId == 505
            assert err.targetEventType == "systemEvent"
            assert err.targetEventName == "system ready"
            assert err.targetEventCode == 202
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 650
            assert err.comparedId == 651
            assert err.comparedClassUuid == secondaryInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "schemaMismatch", "processed": True}) == True
            assert err.subEvent == "schemaMismatch"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_compared_from_instance(secondaryInstance) == False
        assert err.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            err.comparedId = 999

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = IncompatibleEventComparison(**self.baseData)

        try:
            raise err
        except IncompatibleEventComparison as caughtError:
            assert caughtError.id == 8401
            assert caughtError.comparedId == 99
            assert "comparedId: 99" in str(caughtError)

        with self.assertRaises(EventComparisonError):
            raise err
        with self.assertRaises(ClassComparisonError):
            raise err
        with self.assertRaises(ClassComparisonEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(EventError):
            raise err
        with self.assertRaises(EventEvent):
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
        sourceErr = IncompatibleEventComparison(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = IncompatibleEventComparison.__init_from_dict__(exportedDict)
        fromJsonErr = IncompatibleEventComparison.__init_from_json__(exportedJson)
        fromBytesErr = IncompatibleEventComparison.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, IncompatibleEventComparison)
            assert isinstance(reconstructed, EventComparisonError)
            assert isinstance(reconstructed, EventError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "eventComparisonError"

        targetErr = IncompatibleEventComparison(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = IncompatibleEventComparison(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = IncompatibleEventComparison(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = IncompatibleEventComparison(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = IncompatibleEventComparison(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTypeMismatch"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "classTypeMismatch", "new": "resolvedTypeMismatch"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleEventComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="eventComparisonError_identity",
            event="incompatible event comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleEventComparison_identity",
            description="instance of incompatible event comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleEventComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible event comparison error_identity",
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
                received = IncompatibleEventComparison.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = IncompatibleEventComparison.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = IncompatibleEventComparison(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
