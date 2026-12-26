"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedCheckFolderConformity import *

class Test_failedCheckFolderConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderConformity

            test scenarios:
                1. FailedCheckFolderConformity lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedCheckFolderConformity, FolderStateError, ClassStateError, ClassStateEvent, ClassError, FolderError, FolderEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7501,
            "stateName": "isConform",
            "oldState": "False",
            "newState": "True",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "failed-check-conformity-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 76001,
            "eventType": "folderStateError",
            "event": "Failed to check conformity of SensorFolder",
            "subEvent": "conformityCheckAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedCheckFolderConformity",
            "description": "Failed check folder conformity error notification",
            "extraData": {"reason": "corrupted_attribute_state"},
            "classId": 105,
            "classLevel": 2,
            "classCode": 0x515,
            "className": "FailedCheckFolderConformity",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed check folder conformity error class",
            "tags": ["event", "conformity", "failed", "error"],
            "sourceName": "conformity_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_check_folder_conformity_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedCheckFolderConformity(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "folderStateError"
            assert err.stateName == "isConform"
            assert err.oldState == "False"
            assert err.newState == "True"

            targetInstance = Folder(id=560, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 560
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
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedCheckFolderConformity(**self.baseData)

        try:
            raise err
        except FailedCheckFolderConformity as caughtError:
            assert caughtError.id == 7501
            assert caughtError.stateName == "isConform"
            assert "stateName: isConform" in str(caughtError)

        with self.assertRaises(FolderStateError):
            raise err
        with self.assertRaises(ClassStateError):
            raise err
        with self.assertRaises(ClassStateEvent):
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
        sourceErr = FailedCheckFolderConformity(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedCheckFolderConformity.__init_from_dict__(exportedDict)
        fromJsonErr = FailedCheckFolderConformity.__init_from_json__(exportedJson)
        fromBytesErr = FailedCheckFolderConformity.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedCheckFolderConformity)
            assert isinstance(reconstructed, FolderStateError)
            assert isinstance(reconstructed, FolderError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isConform"
            assert reconstructed.eventType == "folderStateError"

        targetErr = FailedCheckFolderConformity(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedCheckFolderConformity(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedCheckFolderConformity(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["oldState"] = "True"
        tamperedErr = FailedCheckFolderConformity(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedCheckFolderConformity(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedConformityCheck"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "conformityCheckAborted", "new": "resolvedConformityCheck"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckFolderConformity(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="folderStateError_identity",
            event="failed check folder conformity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFolderConformity_identity",
            description="instance of failed check folder conformity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFolderConformity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check folder conformity error_identity",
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
                received = FailedCheckFolderConformity.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedCheckFolderConformity.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedCheckFolderConformity(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
