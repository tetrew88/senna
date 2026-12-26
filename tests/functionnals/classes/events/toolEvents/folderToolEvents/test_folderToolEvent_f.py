"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.folderToolEvents.folderToolEvent import *

class Test_folderToolEvent_f(unittest.TestCase):
    """
        functional testing class of the FolderToolEvent

            test scenarios:
                1. FolderToolEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderToolEvent, ToolEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "folderPath": "data/reports",
            "folderAction": "list",
            "targetToolId": 100,
            "targetToolType": "folderTool",
            "targetToolName": "folder manager",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "target-folder-tool-event-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "folderToolEvent",
            "event": "Folder tool event on data/reports",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderToolEvent",
            "description": "Folder tool event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "FolderToolEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder tool event class",
            "tags": ["folderTool", "read", "folder"],
            "sourceName": "folder_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_tool_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderToolEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.folderPath == "data/reports"
            assert evt.folderAction == "list"

            targetInstance = FolderTool(id=310, readOnly=False, className="FolderTool", classId=22, classCode=0x220, toolId=505, toolType="folderTool", toolName="folder manager ready", toolVersion="2.0.2")
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "folderTool"
            assert evt.targetToolName == "folder manager ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"folderPath": "data/backup", "processed": True}) == True
            assert evt.folderPath == "data/backup"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"folderPath": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.folderPath = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderToolEvent(**self.baseData)

        try:
            raise evt
        except FolderToolEvent as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.folderAction == "list"
            assert "folderAction: list" in str(caughtEvent)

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
        sourceEvt = FolderToolEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderToolEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderToolEvent.__init_from_json__(exportedJson)
        fromBytesEvt = FolderToolEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderToolEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.folderPath == sourceEvt.folderPath
            assert reconstructed.folderAction == "list"

        targetEvt = FolderToolEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderToolEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderToolEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["folderPath"] = "rogue/reports"
        tamperedEvt = FolderToolEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderToolEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.folderPath = "data/moved"
            differences = original.diff(cloneEvt)
            assert differences["folderPath"] == {"old": "data/reports", "new": "data/moved"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderToolEvent(
            folderPath="_identity",
            folderAction="_identity",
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
            eventType="folderToolEvent_identity",
            event="folder tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderToolEvent_identity",
            description="instance of folder tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tool event_identity",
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
                received = FolderToolEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderToolEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderToolEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
