"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileConformityChecked import *

class Test_bytesLogFileConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the BytesLogFileConformityChecked

            test scenarios:
                1. BytesLogFileConformityChecked lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (BytesLogFileConformityChecked, FileStateChanged, FileStateEvent, ClassEvent, BytesLogFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3501,
            "stateName": "isConform",
            "oldState": "False",
            "newState": "True",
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
            "targetClassUuid": "conformity-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 36001,
            "eventType": "bytesLogFileStateEvent",
            "event": "Sensor node conformity validated",
            "subEvent": "conformityPassed",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesLogFileConformityChecked",
            "description": "Bytes log file conformity validation notification event",
            "extraData": {"validator": "core_guard"},
            "classId": 59,
            "classLevel": 1,
            "classCode": 0x330,
            "className": "BytesLogFileConformityChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes log file conformity checked event class",
            "tags": ["file", "bytes", "conformity", "state"],
            "sourceName": "conformity_validator",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_conformity_checked_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesLogFileConformityChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "isConform"
            assert evt.oldState == "False"
            assert evt.newState == "True"

            targetInstance = BytesLogFile(id=230, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert targetInstance.check_conformity() == True
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 230
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"oldState": "True", "newState": "False", "processed": True}) == True
            assert evt.oldState == "True"
            assert evt.newState == "False"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newState": "True"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "True"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesLogFileConformityChecked(**self.baseData)

        try:
            raise evt
        except BytesLogFileConformityChecked as caughtEvent:
            assert caughtEvent.id == 3501
            assert caughtEvent.stateName == "isConform"
            assert "stateName: isConform" in str(caughtEvent)

        with self.assertRaises(FileStateChanged):
            raise evt
        with self.assertRaises(FileStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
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
        sourceEvt = BytesLogFileConformityChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesLogFileConformityChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesLogFileConformityChecked.__init_from_json__(exportedJson)
        fromBytesEvt = BytesLogFileConformityChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesLogFileConformityChecked)
            assert isinstance(reconstructed, FileStateChanged)
            assert isinstance(reconstructed, FileStateEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isConform"
            assert reconstructed.oldState == "False"
            assert reconstructed.newState == "True"

        targetEvt = BytesLogFileConformityChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesLogFileConformityChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesLogFileConformityChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = BytesLogFileConformityChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesLogFileConformityChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newState = "False"
            differences = original.diff(cloneEvt)
            assert differences["newState"] == {"old": "True", "new": "False"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileConformityChecked(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateEvent_identity",
            event="bytes log file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of bytes log file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file conformity checked event_identity",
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
                received = BytesLogFileConformityChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesLogFileConformityChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesLogFileConformityChecked(readOnly=False)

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
        for mother in (BytesFileConformityChecked, LogFileConformityChecked, BytesLogFileStateChanged):
            with self.assertRaises(mother):
                raise BytesLogFileConformityChecked()


    """bytes scenarios"""
    def test_scenario_real_bytes_log_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = BytesLogFileConformityChecked(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ("2026-01-01T08:00:00.000000\tINFO\tsenna core\tété\n".encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesLogFileConformityChecked.__init_from_bytes__(instance.to_bytes())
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
            instance = BytesLogFileConformityChecked(readOnly=False)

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

                received = BytesLogFileConformityChecked.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount