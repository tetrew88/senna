"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileInitialized import *

class Test_jsonLogFileInitialized_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFileInitialized

            test scenarios:
                1. JsonLogFileInitialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (JsonLogFileInitialized, FileLifeCycleEvent, ClassEvent, JsonLogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1601,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "initialized-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 17001,
            "eventType": "jsonLogFileLifeCycleEvent",
            "event": "Sensor node instance initialized",
            "subEvent": "nodeReady",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonLogFileInitialized",
            "description": "Json log file initialization notification event",
            "extraData": {"bootTimeMs": 45, "configLoaded": True},
            "classId": 40,
            "classLevel": 1,
            "classCode": 0x311,
            "className": "JsonLogFileInitialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json log file initialized event class",
            "tags": ["file", "json", "initialized", "lifecycle"],
            "sourceName": "boot_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_initialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonLogFileInitialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1601
            assert evt.targetId == 42

            initializedInstance = JsonLogFile(id=135, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(initializedInstance) == True
            assert evt.targetFilePath == initializedInstance.filePath
            assert evt.targetFileName == initializedInstance.fileName
            assert evt.targetFileSize == initializedInstance.fileSize
            assert evt.targetFileChecksum == initializedInstance.fileChecksum
            assert evt.targetId == 135
            assert evt.targetClassUuid == initializedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetId": 136, "processed": True}) == True
            assert evt.targetId == 136
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(initializedInstance) == False
        assert evt.update({"targetId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = JsonLogFileInitialized(**self.baseData)

        try:
            raise evt
        except JsonLogFileInitialized as caughtEvent:
            assert caughtEvent.id == 1601
            assert caughtEvent.targetId == 42
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(FileLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassLifeCycleEvent):
            raise evt
        with self.assertRaises(JsonLogFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = JsonLogFileInitialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonLogFileInitialized.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonLogFileInitialized.__init_from_json__(exportedJson)
        fromBytesEvt = JsonLogFileInitialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonLogFileInitialized)
            assert isinstance(reconstructed, FileLifeCycleEvent)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, JsonLogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = JsonLogFileInitialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonLogFileInitialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonLogFileInitialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = JsonLogFileInitialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFileInitialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetId = 88
            differences = original.diff(cloneEvt)
            assert differences["targetId"] == {"old": 42, "new": 88}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileInitialized(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileLifeCycleEvent_identity",
            event="json log file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of json log file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file initialized event_identity",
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
                received = JsonLogFileInitialized.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonLogFileInitialized.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonLogFileInitialized(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_json_and_log_mothers(self):
        for mother in (JsonFileInitialized, LogFileInitialized, JsonLogFileLifeCycleEvent):
            with self.assertRaises(mother):
                raise JsonLogFileInitialized()


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileInitialized(readOnly=False)

            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", extraData={"zone": "été"}) == True
            validContent = FileTool.read_file(filePath)

            for content, isValid, rootType, length in [
                (validContent, True, "lines", 1),
                (validContent + '{"level": \n', False, "lines", 1),
                (validContent + validContent, True, "lines", 2),
                ("", True, "lines", 0),
            ]:
                assert FileTool.write_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileInitialized.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileInitialized(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert JsonLogFileTool.append_log_entry(filePath, "démarrage réussi", level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileInitialized.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount