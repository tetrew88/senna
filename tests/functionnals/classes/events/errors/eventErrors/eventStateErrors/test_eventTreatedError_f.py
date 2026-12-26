"""extra import"""
import unittest
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventTreatedError import *

class Test_eventTreatedError_f(unittest.TestCase):
    """
        functional testing class of the EventTreatedError

            test scenarios:
                1. EventTreatedError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (EventTreatedError, EventStateError, ClassStateError, ClassStateEvent, ClassError, EventError, EventEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6501,
            "stateName": "processed",
            "oldState": "True",
            "newState": "False",
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "treated-error-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 66001,
            "eventType": "eventStateError",
            "event": "Operation rejected while SensorEvent is still treated",
            "subEvent": "treatedNodeBlocked",
            "eventCode": 409,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "EventTreatedError",
            "description": "Event treated error notification",
            "extraData": {"operation": "unregister_node"},
            "classId": 95,
            "classLevel": 2,
            "classCode": 0x505,
            "className": "EventTreatedError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Event treated error class",
            "tags": ["event", "treated", "error"],
            "sourceName": "node_controller",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_event_treated_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = EventTreatedError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "eventStateError"
            assert err.stateName == "processed"
            assert err.oldState == "True"
            assert err.newState == "False"

            targetInstance = Event(id=460, readOnly=False, processed=True, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 460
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
            assert err.update({"subEvent": "escalatedTreated", "processed": True}) == True
            assert err.subEvent == "escalatedTreated"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = EventTreatedError(**self.baseData)

        try:
            raise err
        except EventTreatedError as caughtError:
            assert caughtError.id == 6501
            assert caughtError.stateName == "processed"
            assert "stateName: processed" in str(caughtError)

        with self.assertRaises(EventStateError):
            raise err
        with self.assertRaises(ClassStateError):
            raise err
        with self.assertRaises(ClassStateEvent):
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
        sourceErr = EventTreatedError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = EventTreatedError.__init_from_dict__(exportedDict)
        fromJsonErr = EventTreatedError.__init_from_json__(exportedJson)
        fromBytesErr = EventTreatedError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, EventTreatedError)
            assert isinstance(reconstructed, EventStateError)
            assert isinstance(reconstructed, EventError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "processed"
            assert reconstructed.eventType == "eventStateError"

        targetErr = EventTreatedError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = EventTreatedError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = EventTreatedError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["oldState"] = "False"
        tamperedErr = EventTreatedError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = EventTreatedError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTreated"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "treatedNodeBlocked", "new": "resolvedTreated"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTreatedError(
            stateName="processed_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="eventStateError_identity",
            event="event treated error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventTreatedError_identity",
            description="instance of event treated error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTreatedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event treated error_identity",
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
                received = EventTreatedError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = EventTreatedError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = EventTreatedError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
