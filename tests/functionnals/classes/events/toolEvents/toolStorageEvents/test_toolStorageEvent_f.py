"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolStorageEvent import *

class Test_toolStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the ToolStorageEvent

            test scenarios:
                1. ToolStorageEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ToolStorageEvent, ClassEvent, ToolEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4001,
            "storageName": "sqlite_store",
            "storageAction": "save",
            "targetToolId": 100,
            "targetToolType": "systemTool",
            "targetToolName": "system scanner",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "storage-target-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 41001,
            "eventType": "toolStorageEvent",
            "event": "Sensor node persisted to storage",
            "subEvent": "commitSuccess",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ToolStorageEvent",
            "description": "Tool storage base event",
            "extraData": {"table": "sensor_nodes"},
            "classId": 64,
            "classLevel": 1,
            "classCode": 0x335,
            "className": "ToolStorageEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool storage event class",
            "tags": ["tool", "storage", "persistence"],
            "sourceName": "storage_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_tool_storage_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ToolStorageEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.storageName == "sqlite_store"
            assert evt.storageAction == "save"
            assert evt.targetId == 42

            targetInstance = Tool(id=280, readOnly=False, className="SystemTool", classId=22, classCode=0x220, toolId=505, toolType="systemTool", toolName="system scanner ready", toolVersion="2.0.2")
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "systemTool"
            assert evt.targetToolName == "system scanner ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 280
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"storageName": "redis_cache", "storageAction": "register", "processed": True}) == True
            assert evt.storageName == "redis_cache"
            assert evt.storageAction == "register"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"storageName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.storageName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ToolStorageEvent(**self.baseData)

        try:
            raise evt
        except ToolStorageEvent as caughtEvent:
            assert caughtEvent.id == 4001
            assert caughtEvent.storageName == "sqlite_store"
            assert "storageName: sqlite_store" in str(caughtEvent)

        with self.assertRaises(ClassStorageEvent):
            raise evt
        with self.assertRaises(ToolEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ToolStorageEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ToolStorageEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ToolStorageEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ToolStorageEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ToolStorageEvent)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == sourceEvt.storageName
            assert reconstructed.storageAction == sourceEvt.storageAction

        targetEvt = ToolStorageEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ToolStorageEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ToolStorageEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageAction"] = "unregister"
        tamperedEvt = ToolStorageEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ToolStorageEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.storageName = "archive_store"
            cloneEvt.storageAction = "load"
            differences = original.diff(cloneEvt)
            assert differences["storageName"] == {"old": "sqlite_store", "new": "archive_store"}
            assert differences["storageAction"] == {"old": "save", "new": "load"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolStorageEvent(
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
            eventType="toolStorageEvent_identity",
            event="tool storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolStorageEvent_identity",
            description="instance of tool storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool storage event_identity",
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
                received = ToolStorageEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ToolStorageEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ToolStorageEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
