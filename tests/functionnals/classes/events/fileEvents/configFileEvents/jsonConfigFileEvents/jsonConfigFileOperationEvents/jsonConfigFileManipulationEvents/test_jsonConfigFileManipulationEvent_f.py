"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileManipulationEvent import *

class Test_jsonConfigFileManipulationEvent_f(unittest.TestCase):
    """
        functional testing class of the JsonConfigFileManipulationEvent

            test scenarios:
                1. JsonConfigFileManipulationEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (JsonConfigFileManipulationEvent, FileOperationEvent, JsonConfigFileEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.json",
            "fileAction": "move",
            "destinationPath": "data/archive/report.json",
            "targetFileSize": 100,
            "targetFileName": "report.json",
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "target-file-manipulation-event-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "jsonConfigFileManipulationEvent",
            "event": "Json config file manipulation event on data/report.json",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonConfigFileManipulationEvent",
            "description": "Json config file manipulation event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "JsonConfigFileManipulationEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json config file manipulation event class",
            "tags": ["file", "json", "move", "file"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_manipulation_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonConfigFileManipulationEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFilePath == "data/report.json"
            assert evt.fileAction == "move"
            assert evt.destinationPath == "data/archive/report.json"

            targetInstance = JsonConfigFile(id=310, readOnly=False, className="JsonConfigFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFilePath": "data/backup.json", "processed": True}) == True
            assert evt.targetFilePath == "data/backup.json"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetFilePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFilePath = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = JsonConfigFileManipulationEvent(**self.baseData)

        try:
            raise evt
        except JsonConfigFileManipulationEvent as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.fileAction == "move"
            assert caughtEvent.destinationPath == "data/archive/report.json"
            assert "fileAction: move" in str(caughtEvent)

        with self.assertRaises(FileOperationEvent):
            raise evt
        with self.assertRaises(JsonConfigFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = JsonConfigFileManipulationEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonConfigFileManipulationEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonConfigFileManipulationEvent.__init_from_json__(exportedJson)
        fromBytesEvt = JsonConfigFileManipulationEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonConfigFileManipulationEvent)
            assert isinstance(reconstructed, FileOperationEvent)
            assert isinstance(reconstructed, JsonConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFilePath == sourceEvt.targetFilePath
            assert reconstructed.fileAction == "move"
            assert reconstructed.destinationPath == "data/archive/report.json"

        targetEvt = JsonConfigFileManipulationEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonConfigFileManipulationEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonConfigFileManipulationEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFilePath"] = "rogue/report.json"
        tamperedEvt = JsonConfigFileManipulationEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonConfigFileManipulationEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFilePath = "data/moved.json"
            differences = original.diff(cloneEvt)
            assert differences["targetFilePath"] == {"old": "data/report.json", "new": "data/moved.json"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileManipulationEvent(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="json config file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of json config file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file manipulation event_identity",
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
                received = JsonConfigFileManipulationEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonConfigFileManipulationEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonConfigFileManipulationEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_json_and_config_mothers(self):
        for mother in (JsonFileManipulationEvent, ConfigFileManipulationEvent, JsonConfigFileOperationEvent):
            with self.assertRaises(mother):
                raise JsonConfigFileManipulationEvent()


    """json scenarios"""
    def test_scenario_real_json_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, readOnly=False)
            instance = JsonConfigFileManipulationEvent(readOnly=False)

            for content, isValid, rootType, length in [
                ('{"nom": "été", "niveau": 3}', True, "object", 2),
                ('{"nom": ', False, "", -1),
                ('[1, 2, 3]', True, "array", 3),
                ('null', True, "null", -1),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """config scenarios"""
    def test_scenario_real_config_completed_then_broken(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            instance = JsonConfigFileManipulationEvent(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "json"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete