"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.toolStorageError import *

class Test_toolStorageError_f(unittest.TestCase):
    """
        functional testing class of the ToolStorageError

            test scenarios:
                1. ToolStorageError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ToolStorageError, ClassStorageError, ClassStorageEvent, ClassError, ToolError, ToolEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10301,
            "storageName": "core_registry",
            "storageAction": "register",
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "storage-error-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 104001,
            "eventType": "toolStorageError",
            "event": "Storage operation failed on SensorTool",
            "subEvent": "storageIoTimeout",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ToolStorageError",
            "description": "Tool storage error notification",
            "extraData": {"backend": "sqlite"},
            "classId": 133,
            "classLevel": 2,
            "classCode": 0x543,
            "className": "ToolStorageError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool storage error class",
            "tags": ["event", "storage", "error"],
            "sourceName": "storage_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_tool_storage_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ToolStorageError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "toolStorageError"
            assert err.storageName == "core_registry"
            assert err.storageAction == "register"

            targetInstance = Tool(id=840, readOnly=False, className="SystemTool", classId=22, classCode=0x220, toolId=505, toolType="systemTool", toolName="system scanner ready", toolVersion="2.0.2")
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 840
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
            assert err.update({"storageAction": "save", "processed": True}) == True
            assert err.storageAction == "save"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"storageName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.storageName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ToolStorageError(**self.baseData)

        try:
            raise err
        except ToolStorageError as caughtError:
            assert caughtError.id == 10301
            assert caughtError.storageName == "core_registry"
            assert "storageName: core_registry" in str(caughtError)

        with self.assertRaises(ClassStorageError):
            raise err
        with self.assertRaises(ClassStorageEvent):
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
        sourceErr = ToolStorageError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ToolStorageError.__init_from_dict__(exportedDict)
        fromJsonErr = ToolStorageError.__init_from_json__(exportedJson)
        fromBytesErr = ToolStorageError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ToolStorageError)
            assert isinstance(reconstructed, ClassStorageError)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ToolError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == "core_registry"
            assert reconstructed.eventType == "toolStorageError"

        targetErr = ToolStorageError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ToolStorageError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ToolStorageError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "forged_storage"
        tamperedErr = ToolStorageError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolStorageError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.storageAction = "load"
            differences = original.diff(cloneErr)
            assert differences["storageAction"] == {"old": "register", "new": "load"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            eventType="toolStorageError_identity",
            event="tool storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolStorageError_identity",
            description="instance of tool storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool storage error of the core_identity",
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
                received = ToolStorageError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolStorageError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolStorageError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
