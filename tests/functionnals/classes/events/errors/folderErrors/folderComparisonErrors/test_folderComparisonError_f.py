"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.folderComparisonError import *

class Test_folderComparisonError_f(unittest.TestCase):
    """
        functional testing class of the FolderComparisonError

            test scenarios:
                1. FolderComparisonError lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FolderComparisonError, ClassComparisonError, ClassComparisonEvent, ClassError, FolderError, FolderEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8101,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorFolderBackup",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "comparison-error-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 82001,
            "eventType": "folderComparisonError",
            "event": "Comparison failure between SensorFolder and SensorFolderBackup",
            "subEvent": "incompatibleInstances",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FolderComparisonError",
            "description": "Folder comparison error notification",
            "extraData": {"reason": "type_mismatch"},
            "classId": 111,
            "classLevel": 2,
            "classCode": 0x521,
            "className": "FolderComparisonError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder comparison error class",
            "tags": ["event", "comparison", "error"],
            "sourceName": "diff_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_folder_comparison_error_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FolderComparisonError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "folderComparisonError"
            assert err.comparedId == 99

            primaryInstance = Folder(id=620, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            secondaryInstance = Folder(id=621, readOnly=False, className="BackupFolder", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.targetFolderPath == primaryInstance.folderPath
            assert err.targetFolderName == primaryInstance.folderName
            assert err.targetFolderSize == primaryInstance.folderSize
            assert err.targetFolderFileCount == primaryInstance.folderFileCount
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 620
            assert err.comparedId == 621
            assert err.comparedClassUuid == secondaryInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "comparisonAborted", "processed": True}) == True
            assert err.subEvent == "comparisonAborted"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_compared_from_instance(secondaryInstance) == False
        assert err.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            err.comparedId = 999

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FolderComparisonError(**self.baseData)

        try:
            raise err
        except FolderComparisonError as caughtError:
            assert caughtError.id == 8101
            assert caughtError.comparedId == 99
            assert "comparedId: 99" in str(caughtError)

        with self.assertRaises(ClassComparisonError):
            raise err
        with self.assertRaises(ClassComparisonEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(FolderError):
            raise err
        with self.assertRaises(FolderEvent):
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
        sourceErr = FolderComparisonError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FolderComparisonError.__init_from_dict__(exportedDict)
        fromJsonErr = FolderComparisonError.__init_from_json__(exportedJson)
        fromBytesErr = FolderComparisonError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FolderComparisonError)
            assert isinstance(reconstructed, ClassComparisonError)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, FolderError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "folderComparisonError"

        targetErr = FolderComparisonError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FolderComparisonError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FolderComparisonError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = FolderComparisonError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderComparisonError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.comparedId = 100
            differences = original.diff(cloneErr)
            assert differences["comparedId"] == {"old": 99, "new": 100}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderComparisonError(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderComparisonError_identity",
            event="folder comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderComparisonError_identity",
            description="instance of folder comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder comparison error of the core_identity",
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
                received = FolderComparisonError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderComparisonError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderComparisonError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
