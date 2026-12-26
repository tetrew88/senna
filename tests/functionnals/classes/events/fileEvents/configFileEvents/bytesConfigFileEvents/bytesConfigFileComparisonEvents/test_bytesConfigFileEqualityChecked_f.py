"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileEqualityChecked import *

class Test_bytesConfigFileEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the BytesConfigFileEqualityChecked

            test scenarios:
                1. BytesConfigFileEqualityChecked lifecycle & automated equality check via check_equality()
                2. Exception raising & hierarchical catching behavior (BytesConfigFileEqualityChecked, FileComparisonEvent, ClassEvent, BytesConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3301,
            "isEqual": False,
            "comparedId": 43,
            "comparedClassUuid": "compared-eq-uuid-5678",
            "comparedClassName": "SensorFile",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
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
            "targetClassUuid": "primary-eq-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 34001,
            "eventType": "bytesConfigFileComparisonEvent",
            "event": "Sensor node equality checked",
            "subEvent": "equalityVerified",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesConfigFileEqualityChecked",
            "description": "Bytes config file equality check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 57,
            "classLevel": 1,
            "classCode": 0x328,
            "className": "BytesConfigFileEqualityChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes config file equality checked event class",
            "tags": ["file", "bytes", "equality", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_equality_checked_lifecycle_and_check_equality(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesConfigFileEqualityChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = BytesConfigFile(id=80, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.check_equality(instA, instB) == True
            assert evt.targetFilePath == instA.filePath
            assert evt.targetFileName == instA.fileName
            assert evt.targetFileSize == instA.fileSize
            assert evt.targetFileChecksum == instA.fileChecksum
            assert evt.isEqual == True
            assert evt.targetId == 80
            assert evt.comparedId == 80

            instB.priority = 3
            assert evt.check_equality(instA, instB) == True
            assert evt.isEqual == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.check_equality(instA, instB) == False
        with self.assertRaises(PermissionError):
            evt.isEqual = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesConfigFileEqualityChecked(**self.baseData)

        try:
            raise evt
        except BytesConfigFileEqualityChecked as caughtEvent:
            assert caughtEvent.id == 3301
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(FileComparisonEvent):
            raise evt
        with self.assertRaises(ClassComparisonEvent):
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
        sourceEvt = BytesConfigFileEqualityChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesConfigFileEqualityChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesConfigFileEqualityChecked.__init_from_json__(exportedJson)
        fromBytesEvt = BytesConfigFileEqualityChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesConfigFileEqualityChecked)
            assert isinstance(reconstructed, FileComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, BytesConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = BytesConfigFileEqualityChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesConfigFileEqualityChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesConfigFileEqualityChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = BytesConfigFileEqualityChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesConfigFileEqualityChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isEqual = True
            differences = original.diff(cloneEvt)
            assert differences["isEqual"] == {"old": False, "new": True}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="bytes config file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of bytes config file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file equality checked event_identity",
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
                received = BytesConfigFileEqualityChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesConfigFileEqualityChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesConfigFileEqualityChecked(readOnly=False)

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
        for mother in (BytesFileEqualityChecked, ConfigFileEqualityChecked, BytesConfigFileComparisonEvent):
            with self.assertRaises(mother):
                raise BytesConfigFileEqualityChecked()


    """bytes scenarios"""
    def test_scenario_real_bytes_config_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.bin")
            targetFile = BytesConfigFile(filePath=filePath, readOnly=False)
            instance = BytesConfigFileEqualityChecked(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ('{"nom": "été"}'.encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
            instance = BytesConfigFileEqualityChecked(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content.encode(BYTES_ENCODING)) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesConfigFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "bytes"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete