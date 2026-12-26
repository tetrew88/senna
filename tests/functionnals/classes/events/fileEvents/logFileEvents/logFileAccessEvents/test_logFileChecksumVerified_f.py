"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumVerified import *

class Test_logFileChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the LogFileChecksumVerified

            test scenarios:
                1. LogFileChecksumVerified lifecycle & automated verification via verify_instance_checksum()
                2. Exception raising & hierarchical catching behavior (LogFileChecksumVerified, FileAccessEvent, ClassEvent, LogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3901,
            "isValid": False,
            "accessorName": "integrity_daemon",
            "accessType": "verify",
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "checksum-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 40001,
            "eventType": "logFileAccessEvent",
            "event": "Sensor node checksum verified",
            "subEvent": "sha256Check",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "LogFileChecksumVerified",
            "description": "Log file checksum verification notification event",
            "extraData": {"algorithm": "sha256"},
            "classId": 63,
            "classLevel": 1,
            "classCode": 0x334,
            "className": "LogFileChecksumVerified",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Log file checksum verified event class",
            "tags": ["file", "json", "checksum", "verified", "access"],
            "sourceName": "integrity_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_json_file_checksum_verified_lifecycle_and_verification(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = LogFileChecksumVerified(**self.baseData)
            assert evt.isConform == True
            assert evt.isValid == False

            targetInstance = LogFile(id=270, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            expectedHash = targetInstance.checksum

            assert evt.verify_instance_checksum(targetInstance, expectedHash) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.isValid == True
            assert evt.targetId == 270

            targetInstance.priority = 3
            assert evt.verify_instance_checksum(targetInstance, expectedHash) == True
            assert evt.isValid == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.verify_instance_checksum(targetInstance, expectedHash) == False
        with self.assertRaises(PermissionError):
            evt.isValid = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = LogFileChecksumVerified(**self.baseData)

        try:
            raise evt
        except LogFileChecksumVerified as caughtEvent:
            assert caughtEvent.id == 3901
            assert caughtEvent.isValid == False
            assert "isValid: False" in str(caughtEvent)

        with self.assertRaises(FileAccessEvent):
            raise evt
        with self.assertRaises(ClassAccessEvent):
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
        sourceEvt = LogFileChecksumVerified(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = LogFileChecksumVerified.__init_from_dict__(exportedDict)
        fromJsonEvt = LogFileChecksumVerified.__init_from_json__(exportedJson)
        fromBytesEvt = LogFileChecksumVerified.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, LogFileChecksumVerified)
            assert isinstance(reconstructed, FileAccessEvent)
            assert isinstance(reconstructed, ClassAccessEvent)
            assert isinstance(reconstructed, LogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.isValid == sourceEvt.isValid

        targetEvt = LogFileChecksumVerified(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = LogFileChecksumVerified(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = LogFileChecksumVerified(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isValid"] = True
        tamperedEvt = LogFileChecksumVerified(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = LogFileChecksumVerified(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isValid = True
            differences = original.diff(cloneEvt)
            assert differences["isValid"] == {"old": False, "new": True}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessEvent_identity",
            event="log file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of log file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file checksum verified event_identity",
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
                received = LogFileChecksumVerified.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = LogFileChecksumVerified.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = LogFileChecksumVerified(readOnly=False)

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
        for mother in (FileChecksumVerified, LogFileAccessEvent):
            with self.assertRaises(mother):
                raise LogFileChecksumVerified()


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = LogFile(filePath=filePath, readOnly=False)
            instance = LogFileChecksumVerified(readOnly=False)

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

                received = LogFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount