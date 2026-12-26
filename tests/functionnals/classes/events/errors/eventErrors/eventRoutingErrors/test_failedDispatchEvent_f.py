"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import *

class Test_failedDispatchEvent_f(unittest.TestCase):
    """
        functional testing class of the FailedDispatchEvent

            test scenarios:
                1. FailedDispatchEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedDispatchEvent, EventRoutingError, EventRoutingEvent, ClassError, EventError, EventEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 12601,
            "busName": "core_bus",
            "handlerName": "",
            "routingAction": "dispatch",
            "routingReason": "bus_closed",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "failed-dispatch-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 127001,
            "eventType": "eventRoutingError",
            "event": "Failed to dispatch SensorEvent on core_bus",
            "subEvent": "busUnavailable",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedDispatchEvent",
            "description": "Failed dispatch event notification",
            "extraData": {"channel": "sensors"},
            "classId": 157,
            "classLevel": 2,
            "classCode": 0x607,
            "className": "FailedDispatchEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed dispatch event error class",
            "tags": ["event", "routing", "failed", "dispatch"],
            "sourceName": "core_bus",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_dispatch_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedDispatchEvent(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "eventRoutingError"
            assert err.busName == "core_bus"
            assert err.handlerName == ""
            assert err.routingAction == "dispatch"
            assert err.routingReason == "bus_closed"

            targetInstance = Event(id=907, readOnly=False, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 907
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
            assert err.update({"busName": "backup_bus", "processed": True}) == True
            assert err.busName == "backup_bus"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"busName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.busName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedDispatchEvent(**self.baseData)

        try:
            raise err
        except FailedDispatchEvent as caughtError:
            assert caughtError.id == 12601
            assert caughtError.busName == "core_bus"
            assert "busName: core_bus" in str(caughtError)

        with self.assertRaises(EventRoutingError):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(EventRoutingEvent):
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
        sourceErr = FailedDispatchEvent(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedDispatchEvent.__init_from_dict__(exportedDict)
        fromJsonErr = FailedDispatchEvent.__init_from_json__(exportedJson)
        fromBytesErr = FailedDispatchEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedDispatchEvent)
            assert isinstance(reconstructed, EventRoutingError)
            assert isinstance(reconstructed, EventRoutingEvent)
            assert isinstance(reconstructed, EventError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.busName == "core_bus"
            assert reconstructed.eventType == "eventRoutingError"

        targetErr = FailedDispatchEvent(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedDispatchEvent(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedDispatchEvent(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["busName"] = "forged_bus"
        tamperedErr = FailedDispatchEvent(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedDispatchEvent(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.busName = "remote_bus"
            differences = original.diff(cloneErr)
            assert differences["busName"] == {"old": "core_bus", "new": "remote_bus"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDispatchEvent(
            busName="_identity",
            handlerName="_identity",
            routingAction="dispatch_identity",
            routingReason="_identity",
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
            eventType="eventRoutingError_identity",
            event="failed dispatch event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDispatchEvent_identity",
            description="instance of failed dispatch event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDispatchEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed dispatch event error_identity",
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
                received = FailedDispatchEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedDispatchEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedDispatchEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
