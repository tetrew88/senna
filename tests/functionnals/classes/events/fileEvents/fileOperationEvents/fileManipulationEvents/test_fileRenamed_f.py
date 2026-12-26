"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileRenamed import *

class Test_fileRenamed_f(unittest.TestCase):
    """
        functional testing class of the FileRenamed

            test scenarios:
                1. FileRenamed lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FileRenamed, FileManipulationEvent, FileOperationEvent, FileEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Real file operation on the disk, traced and transmitted
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "targetFilePath": "data/report.txt",
            "fileAction": "rename",
            "destinationPath": "data/archive/report.txt",
            "targetFileSize": 100,
            "targetFileName": "report.txt",
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "target-file-renamed-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "fileManipulationEvent",
            "event": "File renamed event on data/report.txt",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FileRenamed",
            "description": "File renamed event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "FileRenamed",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "File renamed event class",
            "tags": ["file", "rename", "file"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_file_renamed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FileRenamed(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFilePath == "data/report.txt"
            assert evt.fileAction == "rename"
            assert evt.destinationPath == "data/archive/report.txt"

            targetInstance = File(id=310, readOnly=False, className="File", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFilePath": "data/backup.txt", "processed": True}) == True
            assert evt.targetFilePath == "data/backup.txt"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetFilePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFilePath = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FileRenamed(**self.baseData)

        try:
            raise evt
        except FileRenamed as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.fileAction == "rename"
            assert caughtEvent.destinationPath == "data/archive/report.txt"
            assert "fileAction: rename" in str(caughtEvent)

        with self.assertRaises(FileManipulationEvent):
            raise evt
        with self.assertRaises(FileOperationEvent):
            raise evt
        with self.assertRaises(FileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FileRenamed(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FileRenamed.__init_from_dict__(exportedDict)
        fromJsonEvt = FileRenamed.__init_from_json__(exportedJson)
        fromBytesEvt = FileRenamed.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FileRenamed)
            assert isinstance(reconstructed, FileManipulationEvent)
            assert isinstance(reconstructed, FileOperationEvent)
            assert isinstance(reconstructed, FileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFilePath == sourceEvt.targetFilePath
            assert reconstructed.fileAction == "rename"
            assert reconstructed.destinationPath == "data/archive/report.txt"

        targetEvt = FileRenamed(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FileRenamed(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FileRenamed(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFilePath"] = "rogue/report.txt"
        tamperedEvt = FileRenamed(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileRenamed(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFilePath = "data/moved.txt"
            differences = original.diff(cloneEvt)
            assert differences["targetFilePath"] == {"old": "data/report.txt", "new": "data/moved.txt"}


    """file scenarios"""
    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            destinationPath = str(Path(directory) / "rapport renommé.txt")
            FileTool.write_file(filePath, "contenu")

            targetFile = File(filePath=filePath)
            assert FileTool.rename_file(filePath, Path(destinationPath).name) == True
            evt = FileRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = FileRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileRenamed(
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="file renamed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRenamed_identity",
            description="instance of file renamed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRenamed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file renamed event_identity",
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
                received = FileRenamed.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FileRenamed.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FileRenamed(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
