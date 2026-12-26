"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileLocked import *

class Test_bytesFileLocked_f(unittest.TestCase):
    """
        functional testing class of the BytesFileLocked

            test scenarios:
                1. BytesFileLocked lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (BytesFileLocked, FileStateChanged, FileStateEvent, ClassEvent, BytesFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 901,
            "stateName": "readOnly",
            "oldState": "False",
            "newState": "True",
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/report.bin",
            "targetFileName": "report.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "locked-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 10001,
            "eventType": "bytesFileLocked",
            "event": "Sensor node instance locked",
            "subEvent": "bytesFileLocked",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "BytesFileLocked",
            "description": "Bytes file locking notification event",
            "extraData": {"previousState": False, "newState": True},
            "classId": 33,
            "classLevel": 1,
            "classCode": 0x304,
            "className": "BytesFileLocked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes file locked event class",
            "tags": ["file", "bytes", "locked", "lifecycle"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_bytes_file_locked_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesFileLocked(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 901
            assert evt.stateName == "readOnly"
            assert evt.oldState == "False"
            assert evt.newState == "True"
            assert evt.targetId == 42

            lockedInstance = BytesFile(id=115, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(lockedInstance) == True
            assert evt.targetFilePath == lockedInstance.filePath
            assert evt.targetFileName == lockedInstance.fileName
            assert evt.targetFileSize == lockedInstance.fileSize
            assert evt.targetFileChecksum == lockedInstance.fileChecksum
            assert evt.targetId == 115
            assert evt.targetClassUuid == lockedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetId": 116, "subEvent": "systemEventUpdated", "processed": True}) == True
            assert evt.targetId == 116
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(lockedInstance) == False
        assert evt.update({"newState": "False"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "False"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesFileLocked(**self.baseData)

        try:
            raise evt
        except BytesFileLocked as caughtEvent:
            assert caughtEvent.id == 901
            assert caughtEvent.stateName == "readOnly"
            assert "stateName: readOnly" in str(caughtEvent)

        with self.assertRaises(FileStateChanged):
            raise evt
        with self.assertRaises(FileStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
            raise evt
        with self.assertRaises(BytesFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = BytesFileLocked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesFileLocked.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesFileLocked.__init_from_json__(exportedJson)
        fromBytesEvt = BytesFileLocked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesFileLocked)
            assert isinstance(reconstructed, FileStateChanged)
            assert isinstance(reconstructed, FileStateEvent)
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, BytesFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == sourceEvt.stateName
            assert reconstructed.oldState == sourceEvt.oldState
            assert reconstructed.newState == sourceEvt.newState

        targetEvt = BytesFileLocked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesFileLocked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesFileLocked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = BytesFileLocked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesFileLocked(**self.baseData)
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
        return BytesFileLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of bytes file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file locked event_identity",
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
                received = BytesFileLocked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesFileLocked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesFileLocked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_bytes_mothers(self):
        for mother in (FileLocked, BytesFileStateChanged,):
            with self.assertRaises(mother):
                raise BytesFileLocked()


    """bytes scenarios"""
    def test_scenario_real_bytes_png_then_text_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données été.bin")
            targetFile = BytesFile(filePath=filePath, readOnly=False)
            instance = BytesFileLocked(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                ("été".encode(BYTES_ENCODING), True, "", False),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesFileLocked.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary
