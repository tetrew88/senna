"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFilePathUpdated import *

class Test_bytesConfigFilePathUpdated_f(unittest.TestCase):
    """
        functional testing class of the BytesConfigFilePathUpdated

            test scenarios:
                1. BytesConfigFilePathUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (BytesConfigFilePathUpdated, FileMetadataEvent, ClassEvent, BytesConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2701,
            "metadataField": "filePath",
            "modifiedKeys": ["filePath"],
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.bin",
            "targetFileName": "report.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "config-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 28001,
            "eventType": "bytesConfigFileMetadataEvent",
            "event": "Sensor node filePath updated",
            "subEvent": "calibrationSaved",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesConfigFilePathUpdated",
            "description": "Bytes config file filePath update notification event",
            "extraData": {"operator": "admin"},
            "classId": 51,
            "classLevel": 1,
            "classCode": 0x322,
            "className": "BytesConfigFilePathUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes config file config updated event class",
            "tags": ["file", "bytes", "config", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_config_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesConfigFilePathUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "filePath"
            assert evt.modifiedKeys == ["filePath"]
            assert evt.targetId == 42

            targetInstance = BytesConfigFile(id=190, readOnly=False, className="SystemFile", classId=22, classCode=0x220)
            assert targetInstance.update({"filePath": __file__}) == True
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 190
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"modifiedKeys": ["filePath", "includeChecksum"], "processed": True}) == True
            assert evt.modifiedKeys == ["filePath", "includeChecksum"]
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"modifiedKeys": ["forged"]}) == False
        with self.assertRaises(PermissionError):
            evt.modifiedKeys = ["forged"]

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesConfigFilePathUpdated(**self.baseData)

        try:
            raise evt
        except BytesConfigFilePathUpdated as caughtEvent:
            assert caughtEvent.id == 2701
            assert caughtEvent.metadataField == "filePath"
            assert "metadataField: filePath" in str(caughtEvent)

        with self.assertRaises(FileMetadataEvent):
            raise evt
        with self.assertRaises(ClassMetadataEvent):
            raise evt
        with self.assertRaises(BytesConfigFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = BytesConfigFilePathUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesConfigFilePathUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesConfigFilePathUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = BytesConfigFilePathUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesConfigFilePathUpdated)
            assert isinstance(reconstructed, FileMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, BytesConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == sourceEvt.metadataField
            assert reconstructed.modifiedKeys == sourceEvt.modifiedKeys

        targetEvt = BytesConfigFilePathUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesConfigFilePathUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesConfigFilePathUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["modifiedKeys"] = ["tamperedKey"]
        tamperedEvt = BytesConfigFilePathUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesConfigFilePathUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.modifiedKeys = ["includeChecksum"]
            differences = original.diff(cloneEvt)
            assert differences["modifiedKeys"] == {
                "old": ["filePath"],
                "new": ["includeChecksum"]
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFilePathUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            eventType="fileMetadataEvent_identity",
            event="bytes config file path updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of bytes config file path updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file path updated event_identity",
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
                received = BytesConfigFilePathUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesConfigFilePathUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesConfigFilePathUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_bytes_and_config_mothers(self):
        for mother in (BytesFilePathUpdated, ConfigFilePathUpdated, BytesConfigFileMetadataEvent):
            with self.assertRaises(mother):
                raise BytesConfigFilePathUpdated()


    """bytes scenarios"""
    def test_scenario_real_bytes_config_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.bin")
            targetFile = BytesConfigFile(filePath=filePath, readOnly=False)
            instance = BytesConfigFilePathUpdated(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ('{"nom": "été"}'.encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFilePathUpdated.__init_from_bytes__(instance.to_bytes())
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
            instance = BytesConfigFilePathUpdated(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content.encode(BYTES_ENCODING)) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFilePathUpdated.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "bytes"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete