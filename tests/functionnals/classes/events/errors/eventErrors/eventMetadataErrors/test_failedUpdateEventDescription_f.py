"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventDescription import *

class Test_failedUpdateEventDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventDescription

            test scenarios:
                1. FailedUpdateEventDescription lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUpdateEventDescription, EventMetadataError, ClassMetadataError, ClassMetadataEvent, ClassError, EventError, EventEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9501,
            "metadataField": "description",
            "modifiedKeys": ["description"],
            "targetEventId": 100,
            "targetEventType": "systemEvent",
            "targetEventName": "system boot",
            "targetEventCode": 201,
            "targetId": 42,
            "targetClassUuid": "failed-description-target-uuid-1234",
            "targetClassName": "SensorEvent",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 96001,
            "eventType": "eventMetadataError",
            "event": "Failed to update description on SensorEvent",
            "subEvent": "descriptionUpdateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUpdateEventDescription",
            "description": "Failed update event description error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 125,
            "classLevel": 2,
            "classCode": 0x535,
            "className": "FailedUpdateEventDescription",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed update event description error class",
            "tags": ["event", "description", "update", "failed", "error"],
            "sourceName": "metadata_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_update_event_description_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUpdateEventDescription(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "eventMetadataError"
            assert err.metadataField == "description"
            assert err.modifiedKeys == ["description"]

            targetInstance = Event(id=760, readOnly=True, className="SystemEvent", classId=22, classCode=0x220, eventId=505, eventType="systemEvent", event="system ready", eventCode=202)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 760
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
            assert err.update({"subEvent": "retryScheduled", "processed": True}) == True
            assert err.subEvent == "retryScheduled"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.metadataField = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedUpdateEventDescription(**self.baseData)

        try:
            raise err
        except FailedUpdateEventDescription as caughtError:
            assert caughtError.id == 9501
            assert caughtError.metadataField == "description"
            assert "metadataField: description" in str(caughtError)

        with self.assertRaises(EventMetadataError):
            raise err
        with self.assertRaises(ClassMetadataError):
            raise err
        with self.assertRaises(ClassMetadataEvent):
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
        sourceErr = FailedUpdateEventDescription(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUpdateEventDescription.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUpdateEventDescription.__init_from_json__(exportedJson)
        fromBytesErr = FailedUpdateEventDescription.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUpdateEventDescription)
            assert isinstance(reconstructed, EventMetadataError)
            assert isinstance(reconstructed, EventError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "description"
            assert reconstructed.eventType == "eventMetadataError"

        targetErr = FailedUpdateEventDescription(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUpdateEventDescription(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUpdateEventDescription(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "forgedField"
        tamperedErr = FailedUpdateEventDescription(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUpdateEventDescription(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedDescriptionUpdate"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "descriptionUpdateRejected", "new": "resolvedDescriptionUpdate"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateEventDescription(
            metadataField="description_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="eventMetadataError_identity",
            event="failed update event description_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateEventDescription_identity",
            description="instance of failed update event description error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateEventDescription_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update event description error_identity",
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
                received = FailedUpdateEventDescription.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedUpdateEventDescription.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedUpdateEventDescription(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
