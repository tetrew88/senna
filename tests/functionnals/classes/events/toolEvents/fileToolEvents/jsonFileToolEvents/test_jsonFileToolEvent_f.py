"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.fileToolEvents.jsonFileToolEvents.jsonFileToolEvent import *

class Test_jsonFileToolEvent_f(unittest.TestCase):
    """
        functional testing class of the JsonFileToolEvent

            test scenarios:
                1. JsonFileToolEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (JsonFileToolEvent, FileToolEvent, ToolEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "filePath": "data/report.json",
            "fileAction": "read",
            "targetToolId": 100,
            "targetToolType": "jsonFileTool",
            "targetToolName": "json file manager",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "target-json-file-tool-event-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "jsonFileToolEvent",
            "event": "Json file tool event on data/report.json",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonFileToolEvent",
            "description": "Json file tool event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "JsonFileToolEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json file tool event class",
            "tags": ["jsonFileTool", "read", "file"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_file_tool_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonFileToolEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.filePath == "data/report.json"
            assert evt.fileAction == "read"

            targetInstance = JsonFileTool(id=310, readOnly=False, className="JsonFileTool", classId=22, classCode=0x220, toolId=505, toolType="jsonFileTool", toolName="json file manager ready", toolVersion="2.0.2")
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetToolId == 505
            assert evt.targetToolType == "jsonFileTool"
            assert evt.targetToolName == "json file manager ready"
            assert evt.targetToolVersion == "2.0.2"
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"filePath": "data/backup.json", "processed": True}) == True
            assert evt.filePath == "data/backup.json"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"filePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.filePath = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = JsonFileToolEvent(**self.baseData)

        try:
            raise evt
        except JsonFileToolEvent as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.fileAction == "read"
            assert "fileAction: read" in str(caughtEvent)

        with self.assertRaises(FileToolEvent):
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
        sourceEvt = JsonFileToolEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonFileToolEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonFileToolEvent.__init_from_json__(exportedJson)
        fromBytesEvt = JsonFileToolEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonFileToolEvent)
            assert isinstance(reconstructed, FileToolEvent)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.filePath == sourceEvt.filePath
            assert reconstructed.fileAction == "read"

        targetEvt = JsonFileToolEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonFileToolEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonFileToolEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["filePath"] = "rogue/report.json"
        tamperedEvt = JsonFileToolEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonFileToolEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.filePath = "data/moved.json"
            differences = original.diff(cloneEvt)
            assert differences["filePath"] == {"old": "data/report.json", "new": "data/moved.json"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileToolEvent(
            filePath="_identity",
            fileAction="_identity",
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
            eventType="jsonFileToolEvent_identity",
            event="json file tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="JsonFileToolEvent_identity",
            description="instance of json file tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="JsonFileToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tool event_identity",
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
                received = JsonFileToolEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonFileToolEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonFileToolEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
