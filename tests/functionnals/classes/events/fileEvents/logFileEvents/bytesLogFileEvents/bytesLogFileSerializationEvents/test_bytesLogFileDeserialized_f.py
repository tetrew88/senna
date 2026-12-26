"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileDeserialized import *


class Test_bytesLogFileDeserialized_f(unittest.TestCase):
    """
        functional testing class of the BytesLogFileDeserialized

            test scenarios:
                1. BytesLogFileDeserialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (BytesLogFileDeserialized, FileSerializationEvent, ClassEvent, BytesLogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1501,
            "serializationFormat": "json",
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "deserialized-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 16001,
            "eventType": "bytesLogFileDeserialized",
            "event": "Sensor node instance deserialized",
            "subEvent": "nodeImportedFromJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesLogFileDeserialized",
            "description": "Bytes log file deserialization notification event",
            "extraData": {"encoding": "utf-8", "source": "network_socket"},
            "classId": 39,
            "classLevel": 1,
            "classCode": 0x310,
            "className": "BytesLogFileDeserialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes log file deserialized event class",
            "tags": ["file", "bytes", "deserialized", "transport"],
            "sourceName": "deserializer_service",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_deserialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesLogFileDeserialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1501
            assert evt.serializationFormat == "json"
            assert evt.targetId == 42

            deserializedInstance = BytesLogFile(id=130, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(deserializedInstance) == True
            assert evt.targetFilePath == deserializedInstance.filePath
            assert evt.targetFileName == deserializedInstance.fileName
            assert evt.targetFileSize == deserializedInstance.fileSize
            assert evt.targetFileChecksum == deserializedInstance.fileChecksum
            assert evt.targetId == 130
            assert evt.targetClassUuid == deserializedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"serializationFormat": "bytes", "processed": True}) == True
            assert evt.serializationFormat == "bytes"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(deserializedInstance) == False
        assert evt.update({"serializationFormat": "dict"}) == False
        with self.assertRaises(PermissionError):
            evt.serializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesLogFileDeserialized(**self.baseData)

        try:
            raise evt
        except BytesLogFileDeserialized as caughtEvent:
            assert caughtEvent.id == 1501
            assert caughtEvent.serializationFormat == "json"
            assert "serializationFormat: json" in str(caughtEvent)

        with self.assertRaises(FileSerializationEvent):
            raise evt
        with self.assertRaises(ClassSerializationEvent):
            raise evt
        with self.assertRaises(BytesLogFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = BytesLogFileDeserialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesLogFileDeserialized.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesLogFileDeserialized.__init_from_json__(exportedJson)
        fromBytesEvt = BytesLogFileDeserialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesLogFileDeserialized)
            assert isinstance(reconstructed, FileSerializationEvent)
            assert isinstance(reconstructed, ClassSerializationEvent)
            assert isinstance(reconstructed, BytesLogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == sourceEvt.serializationFormat
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = BytesLogFileDeserialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesLogFileDeserialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesLogFileDeserialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "bytes"
        tamperedEvt = BytesLogFileDeserialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesLogFileDeserialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.serializationFormat = "dict"
            differences = original.diff(cloneEvt)
            assert differences["serializationFormat"] == {"old": "json", "new": "dict"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDeserialized(
            serializationFormat="json_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileSerializationEvent_identity",
            event="bytes log file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of bytes log file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file deserialized event_identity",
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
                received = BytesLogFileDeserialized.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesLogFileDeserialized.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesLogFileDeserialized(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_bytes_and_log_mothers(self):
        for mother in (BytesFileDeserialized, LogFileDeserialized, BytesLogFileSerializationEvent):
            with self.assertRaises(mother):
                raise BytesLogFileDeserialized()


    """bytes scenarios"""
    def test_scenario_real_bytes_log_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = BytesLogFileDeserialized(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ("2026-01-01T08:00:00.000000\tINFO\tsenna core\tété\n".encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesLogFileDeserialized.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = BytesLogFileDeserialized(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert BytesLogFileTool.append_log_entry(filePath, "démarrage réussi".encode(BYTES_ENCODING), level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesLogFileDeserialized.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount