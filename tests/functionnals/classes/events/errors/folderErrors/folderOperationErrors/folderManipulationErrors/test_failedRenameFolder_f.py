"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedRenameFolder import *

class Test_failedRenameFolder_f(unittest.TestCase):
    """
        functional testing class of the FailedRenameFolder

            test scenarios:
                1. FailedRenameFolder lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedRenameFolder, FolderManipulationError, FolderManipulationEvent, FolderOperationError, FolderOperationEvent, FolderError, FolderEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Real folder operation on the disk, traced and transmitted
    """

    def setUp(self):
        self.baseData = {
            "id": 10601,
            "targetFolderPath": "data/reports",
            "folderAction": "rename",
            "destinationPath": "data/archive/reports",
            "targetFolderSize": 100,
            "targetFolderName": "reports",
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "target-failed-rename-folder-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 107001,
            "eventType": "folderManipulationError",
            "event": "Failed rename folder error on data/reports",
            "subEvent": "operationFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedRenameFolder",
            "description": "Failed rename folder error notification",
            "extraData": {"origin": "nightly job"},
            "classId": 136,
            "classLevel": 2,
            "classCode": 0x546,
            "className": "FailedRenameFolder",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed rename folder error class",
            "tags": ["folder", "rename", "error"],
            "sourceName": "folder_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_rename_folder_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedRenameFolder(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "folderManipulationError"
            assert err.targetFolderPath == "data/reports"
            assert err.folderAction == "rename"
            assert err.destinationPath == "data/archive/reports"

            targetInstance = Folder(id=870, readOnly=False, className="Folder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 870
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFolderSize == targetInstance.folderSize
            assert err.targetFolderPath == targetInstance.folderPath
            assert err.targetFolderName == targetInstance.folderName
            assert err.targetFolderFileCount == targetInstance.folderFileCount

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"targetFolderPath": "data/backup", "processed": True}) == True
            assert err.targetFolderPath == "data/backup"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"targetFolderPath": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.targetFolderPath = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedRenameFolder(**self.baseData)

        try:
            raise err
        except FailedRenameFolder as caughtError:
            assert caughtError.id == 10601
            assert caughtError.targetFolderPath == "data/reports"
            assert "targetFolderPath: data/reports" in str(caughtError)

        with self.assertRaises(FolderManipulationError):
            raise err
        with self.assertRaises(FolderManipulationEvent):
            raise err
        with self.assertRaises(FolderOperationError):
            raise err
        with self.assertRaises(FolderOperationEvent):
            raise err
        with self.assertRaises(FolderError):
            raise err
        with self.assertRaises(FolderEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(ClassEvent):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Event):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = FailedRenameFolder(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedRenameFolder.__init_from_dict__(exportedDict)
        fromJsonErr = FailedRenameFolder.__init_from_json__(exportedJson)
        fromBytesErr = FailedRenameFolder.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedRenameFolder)
            assert isinstance(reconstructed, FolderManipulationError)
            assert isinstance(reconstructed, FolderManipulationEvent)
            assert isinstance(reconstructed, FolderOperationError)
            assert isinstance(reconstructed, FolderOperationEvent)
            assert isinstance(reconstructed, FolderError)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFolderPath == "data/reports"
            assert reconstructed.eventType == "folderManipulationError"

        targetErr = FailedRenameFolder(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedRenameFolder(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedRenameFolder(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFolderPath"] = "forged/path"
        tamperedErr = FailedRenameFolder(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedRenameFolder(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.targetFolderPath = "data/moved"
            differences = original.diff(cloneErr)
            assert differences["targetFolderPath"] == {"old": "data/reports", "new": "data/moved"}


    """folder scenarios"""
    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            destinationPath = str(Path(directory) / "sous" / "dossier")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            assert FolderTool.rename_folder(folderPath, "sous/dossier") == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedRenameFolder(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True
            assert FolderTool.folder_exists(err.targetFolderPath) == True

            received = FailedRenameFolder.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFolderSize == targetFolder.folderSize


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameFolder(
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
            eventType="folderManipulationError_identity",
            event="failed rename folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFolder_identity",
            description="instance of failed rename folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename folder error_identity",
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
                received = FailedRenameFolder.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedRenameFolder.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedRenameFolder(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
