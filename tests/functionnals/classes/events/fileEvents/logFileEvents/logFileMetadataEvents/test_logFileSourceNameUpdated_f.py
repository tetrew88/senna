"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileSourceNameUpdated import *

class Test_logFileSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the LogFileSourceNameUpdated

            test scenarios:
                1. LogFileSourceNameUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (LogFileSourceNameUpdated, FileMetadataEvent, ClassEvent, LogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2901,
            "metadataField": "sourceName",
            "modifiedKeys": [],
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "srcname-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 30001,
            "eventType": "logFileMetadataEvent",
            "event": "Sensor node source name updated",
            "subEvent": "sourceReassigned",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "LogFileSourceNameUpdated",
            "description": "Log file sourceName update notification event",
            "extraData": {"oldSource": "senna core", "newSource": "mqtt_gateway_1"},
            "classId": 53,
            "classLevel": 1,
            "classCode": 0x324,
            "className": "LogFileSourceNameUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Log file source name updated event class",
            "tags": ["file", "json", "sourcename", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_sourcename_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = LogFileSourceNameUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "sourceName"
            assert evt.targetId == 42

            targetInstance = LogFile(id=205, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            targetInstance.sourceName = "mqtt_gateway_1"
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 205
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "sourceConfirmed", "processed": True}) == True
            assert evt.subEvent == "sourceConfirmed"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = LogFileSourceNameUpdated(**self.baseData)

        try:
            raise evt
        except LogFileSourceNameUpdated as caughtEvent:
            assert caughtEvent.id == 2901
            assert caughtEvent.metadataField == "sourceName"
            assert "metadataField: sourceName" in str(caughtEvent)

        with self.assertRaises(FileMetadataEvent):
            raise evt
        with self.assertRaises(ClassMetadataEvent):
            raise evt
        with self.assertRaises(LogFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = LogFileSourceNameUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = LogFileSourceNameUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = LogFileSourceNameUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = LogFileSourceNameUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, LogFileSourceNameUpdated)
            assert isinstance(reconstructed, FileMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, LogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "sourceName"
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = LogFileSourceNameUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = LogFileSourceNameUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = LogFileSourceNameUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["sourceName"] = "tampered_source"
        tamperedEvt = LogFileSourceNameUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = LogFileSourceNameUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.sourceName = "updated_tracker"
            differences = original.diff(cloneEvt)
            assert differences["sourceName"] == {
                "old": "metadata_tracker",
                "new": "updated_tracker"
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            eventType="fileMetadataEvent_identity",
            event="log file source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSourceNameUpdated_identity",
            description="instance of log file source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file source name updated event_identity",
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
                received = LogFileSourceNameUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = LogFileSourceNameUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = LogFileSourceNameUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_log_mothers(self):
        for mother in (FileSourceNameUpdated, LogFileMetadataEvent):
            with self.assertRaises(mother):
                raise LogFileSourceNameUpdated()


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = LogFile(filePath=filePath, readOnly=False)
            instance = LogFileSourceNameUpdated(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert LogFileTool.append_log_entry(filePath, "démarrage réussi", level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = LogFileSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount