"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveUpdated import *

class Test_logFileTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the LogFileTimeToLiveUpdated

            test scenarios:
                1. LogFileTimeToLiveUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (LogFileTimeToLiveUpdated, FileLifeCycleEvent, ClassEvent, LogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4501,
            "oldTimeToLive": 60,
            "newTimeToLive": 600,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "ttl-updated-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 46001,
            "eventType": "logFileLifeCycleEvent",
            "event": "Sensor node timeToLive updated",
            "subEvent": "ttlExtended",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "LogFileTimeToLiveUpdated",
            "description": "LogFile TTL modification notification event",
            "extraData": {"policy": "extended_retention"},
            "classId": 69,
            "classLevel": 1,
            "classCode": 0x340,
            "className": "LogFileTimeToLiveUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Log file time to live updated event class",
            "tags": ["file", "json", "ttl", "updated", "lifecycle"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_ttl_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = LogFileTimeToLiveUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.oldTimeToLive == 60
            assert evt.newTimeToLive == 600

            targetInstance = LogFile(id=330, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__, timeToLive=120)
            oldTtl = targetInstance.timeToLive
            targetInstance.timeToLive = 900
            newTtl = targetInstance.timeToLive

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.update({"oldTimeToLive": oldTtl, "newTimeToLive": newTtl}) == True
            assert evt.targetId == 330
            assert evt.oldTimeToLive == 120
            assert evt.newTimeToLive == 900

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newTimeToLive": 0}) == False
        with self.assertRaises(PermissionError):
            evt.newTimeToLive = 0

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = LogFileTimeToLiveUpdated(**self.baseData)

        try:
            raise evt
        except LogFileTimeToLiveUpdated as caughtEvent:
            assert caughtEvent.id == 4501
            assert caughtEvent.newTimeToLive == 600
            assert "newTimeToLive: 600" in str(caughtEvent)

        with self.assertRaises(FileLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassLifeCycleEvent):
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
        sourceEvt = LogFileTimeToLiveUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = LogFileTimeToLiveUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = LogFileTimeToLiveUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = LogFileTimeToLiveUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, LogFileTimeToLiveUpdated)
            assert isinstance(reconstructed, FileLifeCycleEvent)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, LogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.oldTimeToLive == sourceEvt.oldTimeToLive
            assert reconstructed.newTimeToLive == sourceEvt.newTimeToLive

        targetEvt = LogFileTimeToLiveUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = LogFileTimeToLiveUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = LogFileTimeToLiveUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newTimeToLive"] = 0
        tamperedEvt = LogFileTimeToLiveUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = LogFileTimeToLiveUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newTimeToLive = 1200
            differences = original.diff(cloneEvt)
            assert differences["newTimeToLive"] == {"old": 600, "new": 1200}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="log file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of log file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file time to live updated event_identity",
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
                received = LogFileTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = LogFileTimeToLiveUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = LogFileTimeToLiveUpdated(readOnly=False)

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
        for mother in (FileTimeToLiveUpdated, LogFileLifeCycleEvent):
            with self.assertRaises(mother):
                raise LogFileTimeToLiveUpdated()


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = LogFile(filePath=filePath, readOnly=False)
            instance = LogFileTimeToLiveUpdated(readOnly=False)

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

                received = LogFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount