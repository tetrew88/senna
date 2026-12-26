"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagAdded import *

class Test_logFileTagAdded_f(unittest.TestCase):
    """
        functional testing class of the LogFileTagAdded

            test scenarios:
                1. LogFileTagAdded lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (LogFileTagAdded, FileTagsEvent, ClassEvent, LogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1801,
            "targetTag": "production_ready",
            "tagAction": "added",
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "tag-added-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 19001,
            "eventType": "logFileTagAdded",
            "event": "Tag added to sensor node",
            "subEvent": "tagAdded",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "LogFileTagAdded",
            "description": "Log file tag addition notification event",
            "extraData": {"totalTags": 3},
            "classId": 42,
            "classLevel": 1,
            "classCode": 0x313,
            "className": "LogFileTagAdded",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Log file tag added event class",
            "tags": ["file", "json", "tag", "added"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_tag_added_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = LogFileTagAdded(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1801
            assert evt.tagAction == "added"
            assert evt.targetTag == "production_ready"
            assert evt.targetId == 42
            assert evt.processed == False

            # Simulation d'ajout réel de tag sur une instance LogFile
            taggedInstance = LogFile(
                id=145,
                readOnly=False,
                className="SystemFile",
                classId=22,
                classCode=0x220,
                filePath=__file__
            )
            taggedInstance.add_tag("calibrated")

            assert evt.set_target_from_instance(taggedInstance) == True
            assert evt.targetFilePath == taggedInstance.filePath
            assert evt.targetFileName == taggedInstance.fileName
            assert evt.targetFileSize == taggedInstance.fileSize
            assert evt.targetFileChecksum == taggedInstance.fileChecksum
            assert evt.targetId == 145
            assert evt.targetClassUuid == taggedInstance.uuid
            assert evt.targetClassName == "SystemFile"

            # Traitement et remise en file
            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({
                "targetTag": "calibrated",
                "subEvent": "thermostatTagAdded",
                "processed": True
            }) == True
            assert evt.targetTag == "calibrated"
            assert evt.subEvent == "thermostatTagAdded"
            assert evt.processed == True

        # Verrouillage (readOnly)
        assert evt.lock() == True
        assert evt.set_target_from_instance(taggedInstance) == False
        assert evt.untreat() == False
        assert evt.update({"targetTag": "forged_tag"}) == False

        with self.assertRaises(PermissionError):
            evt.targetTag = "forged_tag"

        assert evt.unlock() == True
        assert evt.untreat() == True
        assert evt.processed == False

    def test_scenario_exception_raising_and_catching(self):
        evt = LogFileTagAdded(**self.baseData)

        try:
            raise evt
        except LogFileTagAdded as caughtEvent:
            assert caughtEvent.id == 1801
            assert caughtEvent.tagAction == "added"
            assert caughtEvent.targetTag == "production_ready"
            assert caughtEvent.targetId == 42
            assert caughtEvent.event == "Tag added to sensor node"
            assert caughtEvent.args == ("Tag added to sensor node",)
            assert "targetTag: production_ready" in str(caughtEvent)

        with self.assertRaises(FileTagsEvent):
            raise evt

        with self.assertRaises(ClassTagsEvent):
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
        sourceEvt = LogFileTagAdded(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = LogFileTagAdded.__init_from_dict__(exportedDict)
        fromJsonEvt = LogFileTagAdded.__init_from_json__(exportedJson)
        fromBytesEvt = LogFileTagAdded.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, LogFileTagAdded)
            assert isinstance(reconstructed, FileTagsEvent)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, LogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetTag == sourceEvt.targetTag
            assert reconstructed.tagAction == sourceEvt.tagAction
            assert reconstructed.targetId == sourceEvt.targetId
            assert reconstructed.eventType == "logFileTagAdded"

        targetEvt = LogFileTagAdded(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = LogFileTagAdded(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = LogFileTagAdded(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = LogFileTagAdded(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = LogFileTagAdded(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt.id == original.id
            assert cloneEvt.targetTag == original.targetTag
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTag = "verified_sensor"
            cloneEvt.targetId = 88

            differences = original.diff(cloneEvt)
            assert "targetTag" in differences
            assert differences["targetTag"] == {"old": "production_ready", "new": "verified_sensor"}
            assert "targetId" in differences
            assert differences["targetId"] == {"old": 42, "new": 88}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            eventType="fileTagsEvent_identity",
            event="log file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of log file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file tag added event_identity",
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
                received = LogFileTagAdded.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = LogFileTagAdded.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = LogFileTagAdded(readOnly=False)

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
        for mother in (FileTagAdded, LogFileTagsEvent):
            with self.assertRaises(mother):
                raise LogFileTagAdded()


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = LogFile(filePath=filePath, readOnly=False)
            instance = LogFileTagAdded(readOnly=False)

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

                received = LogFileTagAdded.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount