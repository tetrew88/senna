"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderSourceName import *

class Test_failedUpdateFolderSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderSourceName

            test scenarios:
                1. FailedUpdateFolderSourceName lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUpdateFolderSourceName, FolderMetadataError, ClassMetadataError, ClassMetadataEvent, ClassError, FolderError, FolderEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9801,
            "metadataField": "sourceName",
            "modifiedKeys": ["sourceName"],
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "failed-sourcename-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 99001,
            "eventType": "folderMetadataError",
            "event": "Failed to update sourceName on SensorFolder",
            "subEvent": "sourceNameUpdateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUpdateFolderSourceName",
            "description": "Failed update folder source name error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 128,
            "classLevel": 2,
            "classCode": 0x538,
            "className": "FailedUpdateFolderSourceName",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed update folder source name error class",
            "tags": ["event", "sourcename", "update", "failed", "error"],
            "sourceName": "metadata_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_update_folder_sourcename_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUpdateFolderSourceName(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "folderMetadataError"
            assert err.metadataField == "sourceName"
            assert err.modifiedKeys == ["sourceName"]

            targetInstance = Folder(id=790, readOnly=True, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 790
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFolderPath == targetInstance.folderPath
            assert err.targetFolderName == targetInstance.folderName
            assert err.targetFolderSize == targetInstance.folderSize
            assert err.targetFolderFileCount == targetInstance.folderFileCount

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "retryScheduled", "processed": True}) == True
            assert err.subEvent == "retryScheduled"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.metadataField = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedUpdateFolderSourceName(**self.baseData)

        try:
            raise err
        except FailedUpdateFolderSourceName as caughtError:
            assert caughtError.id == 9801
            assert caughtError.metadataField == "sourceName"
            assert "metadataField: sourceName" in str(caughtError)

        with self.assertRaises(FolderMetadataError):
            raise err
        with self.assertRaises(ClassMetadataError):
            raise err
        with self.assertRaises(ClassMetadataEvent):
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
        sourceErr = FailedUpdateFolderSourceName(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUpdateFolderSourceName.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUpdateFolderSourceName.__init_from_json__(exportedJson)
        fromBytesErr = FailedUpdateFolderSourceName.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUpdateFolderSourceName)
            assert isinstance(reconstructed, FolderMetadataError)
            assert isinstance(reconstructed, FolderError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "sourceName"
            assert reconstructed.eventType == "folderMetadataError"

        targetErr = FailedUpdateFolderSourceName(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUpdateFolderSourceName(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUpdateFolderSourceName(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "forgedField"
        tamperedErr = FailedUpdateFolderSourceName(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUpdateFolderSourceName(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedSourceNameUpdate"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "sourceNameUpdateRejected", "new": "resolvedSourceNameUpdate"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFolderSourceName(
            metadataField="sourceName_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="folderMetadataError_identity",
            event="failed update folder source name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFolderSourceName_identity",
            description="instance of failed update folder source name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFolderSourceName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update folder source name error_identity",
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
                received = FailedUpdateFolderSourceName.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedUpdateFolderSourceName.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedUpdateFolderSourceName(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
