"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileEvent import *

class Test_bytesConfigFileEvent_f(unittest.TestCase):
    """
        functional testing class of the BytesConfigFileEvent

            test scenarios:
                1. BytesConfigFileEvent lifecycle & target file binding via set_target_from_file()
                2. Exception raising & multiple inheritance catching behavior (BytesConfigFileEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/sensor.bin",
            "targetFileName": "sensor.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "file-event-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "bytesConfigFileEvent",
            "event": "Meta event tracking class sensor",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesConfigFileEvent",
            "description": "Bytes config file event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "BytesConfigFileEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes config file event class",
            "tags": ["file", "bytes", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesConfigFileEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFileSize == 100

            targetEvt = BytesConfigFile(id=77, className="SystemFile", classId=30, classCode=0x300, filePath=__file__, readOnly=False)
            assert evt.set_target_from_file(targetEvt) == True
            assert evt.targetId == 77
            assert evt.targetClassUuid == targetEvt.uuid
            assert evt.targetClassName == "SystemFile"
            assert evt.targetFilePath == targetEvt.filePath
            assert evt.targetFileName == targetEvt.fileName
            assert evt.targetFileSize == targetEvt.fileSize
            assert evt.targetFileChecksum == targetEvt.fileChecksum

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFileName": "system scanner ready", "processed": True}) == True
            assert evt.targetFileName == "system scanner ready"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_file(targetEvt) == False
        assert evt.update({"targetFileName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFileName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = BytesConfigFileEvent(**self.baseData)

        try:
            raise evt
        except BytesConfigFileEvent as caughtEvt:
            assert caughtEvt.id == 2001
            assert caughtEvt.targetFileSize == 100
            assert "targetFileSize: 100" in str(caughtEvt)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = BytesConfigFileEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesConfigFileEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesConfigFileEvent.__init_from_json__(exportedJson)
        fromBytesEvt = BytesConfigFileEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetFileSize == 100
            assert reconstructed.targetClassUuid == "file-event-target-uuid-1234"

        targetEvt = BytesConfigFileEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesConfigFileEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesConfigFileEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFileSize"] = 999
        tamperedEvt = BytesConfigFileEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesConfigFileEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFileName = "class sensor updated"
            differences = original.diff(cloneEvt)
            assert differences["targetFileName"] == {"old": "sensor.bin", "new": "class sensor updated"}


    """bytes scenarios"""
    def test_scenario_real_bytes_config_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.bin")
            targetFile = BytesConfigFile(filePath=filePath, readOnly=False)
            instance = BytesConfigFileEvent(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ('{"nom": "été"}'.encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFileEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary


    """config scenarios"""
    def test_scenario_real_config_completed_then_broken(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.bin")
            targetFile = BytesConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            instance = BytesConfigFileEvent(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content.encode(BYTES_ENCODING)) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFileEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "bytes"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete