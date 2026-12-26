"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCreatedOnDisk import *

class Test_folderCreatedOnDisk_f(unittest.TestCase):
    """
        functional testing class of the FolderCreatedOnDisk

            test scenarios:
                1. FolderCreatedOnDisk lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderCreatedOnDisk, FolderManipulationEvent, FolderOperationEvent, FolderEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Real folder operation on the disk, traced and transmitted
    """

    def setUp(self):
        self.baseData = {
            "id": 4301,
            "targetFolderPath": "data/reports",
            "folderAction": "create",
            "destinationPath": "",
            "targetFolderSize": 100,
            "targetFolderName": "reports",
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "target-folder-created-on-disk-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 44001,
            "eventType": "folderManipulationEvent",
            "event": "Folder created on disk event on data/reports",
            "subEvent": "operationDone",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderCreatedOnDisk",
            "description": "Folder created on disk event notification",
            "extraData": {"origin": "nightly job"},
            "classId": 67,
            "classLevel": 1,
            "classCode": 0x338,
            "className": "FolderCreatedOnDisk",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder created on disk event class",
            "tags": ["folder", "create"],
            "sourceName": "folder_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_created_on_disk_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderCreatedOnDisk(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFolderPath == "data/reports"
            assert evt.folderAction == "create"
            assert evt.destinationPath == ""

            targetInstance = Folder(id=310, readOnly=False, className="Folder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.targetId == 310
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFolderPath": "data/backup", "processed": True}) == True
            assert evt.targetFolderPath == "data/backup"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetFolderPath": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFolderPath = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderCreatedOnDisk(**self.baseData)

        try:
            raise evt
        except FolderCreatedOnDisk as caughtEvent:
            assert caughtEvent.id == 4301
            assert caughtEvent.folderAction == "create"
            assert caughtEvent.destinationPath == ""
            assert "folderAction: create" in str(caughtEvent)

        with self.assertRaises(FolderManipulationEvent):
            raise evt
        with self.assertRaises(FolderOperationEvent):
            raise evt
        with self.assertRaises(FolderEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FolderCreatedOnDisk(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderCreatedOnDisk.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderCreatedOnDisk.__init_from_json__(exportedJson)
        fromBytesEvt = FolderCreatedOnDisk.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderCreatedOnDisk)
            assert isinstance(reconstructed, FolderManipulationEvent)
            assert isinstance(reconstructed, FolderOperationEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFolderPath == sourceEvt.targetFolderPath
            assert reconstructed.folderAction == "create"
            assert reconstructed.destinationPath == ""

        targetEvt = FolderCreatedOnDisk(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderCreatedOnDisk(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderCreatedOnDisk(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFolderPath"] = "rogue/reports"
        tamperedEvt = FolderCreatedOnDisk(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderCreatedOnDisk(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFolderPath = "data/moved"
            differences = original.diff(cloneEvt)
            assert differences["targetFolderPath"] == {"old": "data/reports", "new": "data/moved"}


    """folder scenarios"""
    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")

            assert FolderTool.create_folder(folderPath) == True
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            evt = FolderCreatedOnDisk(readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True
            assert FolderTool.is_folder_empty(evt.targetFolderPath) == True

            received = FolderCreatedOnDisk.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "create"
            assert received.targetFolderSize == targetFolder.folderSize


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderCreatedOnDisk(
            targetFolderPath="_identity",
            folderAction="_identity",
            destinationPath="_identity",
            targetFolderSize=1,
            targetFolderName="_identity",
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderManipulationEvent_identity",
            event="folder created on disk_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderCreatedOnDisk_identity",
            description="instance of folder created on disk event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderCreatedOnDisk_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder created on disk event_identity",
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
                received = FolderCreatedOnDisk.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderCreatedOnDisk.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderCreatedOnDisk(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
