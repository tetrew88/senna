"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolIdentity import *

class Test_failedUpdateToolIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolIdentity

            test scenarios:
                1. FailedUpdateToolIdentity lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUpdateToolIdentity, ToolMetadataError, ClassMetadataError, ClassMetadataEvent, ClassError, ToolError, ToolEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9701,
            "metadataField": "identity",
            "modifiedKeys": ["className", "classCode"],
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "failed-identity-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 98001,
            "eventType": "toolMetadataError",
            "event": "Failed to update identity on SensorTool",
            "subEvent": "identityUpdateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUpdateToolIdentity",
            "description": "Failed update tool identity error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 127,
            "classLevel": 2,
            "classCode": 0x537,
            "className": "FailedUpdateToolIdentity",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed update tool identity error class",
            "tags": ["event", "identity", "update", "failed", "error"],
            "sourceName": "metadata_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_update_tool_identity_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUpdateToolIdentity(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "toolMetadataError"
            assert err.metadataField == "identity"
            assert err.modifiedKeys == ["className", "classCode"]

            targetInstance = Tool(id=780, readOnly=True, className="SystemTool", classId=22, classCode=0x220, toolId=505, toolType="systemTool", toolName="system scanner ready", toolVersion="2.0.2")
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 780
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetToolId == 505
            assert err.targetToolType == "systemTool"
            assert err.targetToolName == "system scanner ready"
            assert err.targetToolVersion == "2.0.2"

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"modifiedKeys": ["className", "classCode", "classLevel"], "processed": True}) == True
            assert err.modifiedKeys == ["className", "classCode", "classLevel"]
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.metadataField = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedUpdateToolIdentity(**self.baseData)

        try:
            raise err
        except FailedUpdateToolIdentity as caughtError:
            assert caughtError.id == 9701
            assert caughtError.metadataField == "identity"
            assert "metadataField: identity" in str(caughtError)

        with self.assertRaises(ToolMetadataError):
            raise err
        with self.assertRaises(ClassMetadataError):
            raise err
        with self.assertRaises(ClassMetadataEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(ToolError):
            raise err
        with self.assertRaises(ToolEvent):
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
        sourceErr = FailedUpdateToolIdentity(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUpdateToolIdentity.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUpdateToolIdentity.__init_from_json__(exportedJson)
        fromBytesErr = FailedUpdateToolIdentity.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUpdateToolIdentity)
            assert isinstance(reconstructed, ToolMetadataError)
            assert isinstance(reconstructed, ToolError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "identity"
            assert reconstructed.eventType == "toolMetadataError"

        targetErr = FailedUpdateToolIdentity(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUpdateToolIdentity(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUpdateToolIdentity(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "forgedField"
        tamperedErr = FailedUpdateToolIdentity(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUpdateToolIdentity(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedIdentityUpdate"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "identityUpdateRejected", "new": "resolvedIdentityUpdate"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateToolIdentity(
            metadataField="identity_identity",
            modifiedKeys=['description', 'tags'],
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="toolMetadataError_identity",
            event="failed update tool identity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateToolIdentity_identity",
            description="instance of failed update tool identity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateToolIdentity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update tool identity error_identity",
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
                received = FailedUpdateToolIdentity.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedUpdateToolIdentity.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedUpdateToolIdentity(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
