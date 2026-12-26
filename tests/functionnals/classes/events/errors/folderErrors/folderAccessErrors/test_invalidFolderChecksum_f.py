"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.invalidFolderChecksum import *

class Test_invalidFolderChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidFolderChecksum

            test scenarios:
                1. InvalidFolderChecksum tampering detection via verify_instance_checksum() & lifecycle
                2. Exception raising & multiple inheritance catching behavior (InvalidFolderChecksum, FolderAccessError, ClassAccessError, ClassAccessEvent, ClassError, FolderError, FolderEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7701,
            "expectedChecksum": "a" * 64,
            "actualChecksum": "b" * 64,
            "accessorName": "integrity_guard",
            "accessType": "verify",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "invalid-checksum-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 78001,
            "eventType": "folderAccessError",
            "event": "Checksum mismatch detected on SensorFolder",
            "subEvent": "checksumTampered",
            "eventCode": 422,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "InvalidFolderChecksum",
            "description": "Invalid folder checksum error notification",
            "extraData": {"source": "network_transfer"},
            "classId": 107,
            "classLevel": 3,
            "classCode": 0x517,
            "className": "InvalidFolderChecksum",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Invalid folder checksum error class",
            "tags": ["event", "checksum", "invalid", "error"],
            "sourceName": "integrity_guard",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_tampering_detection_and_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = InvalidFolderChecksum(**self.baseData)
            node = Folder(id=580, readOnly=False, className="SystemFolder", classId=22, classCode=0x220)
            trustedChecksum = node.checksum

            assert err.verify_instance_checksum(node, trustedChecksum) == False

            node.priority = 3
            assert err.verify_instance_checksum(node, trustedChecksum) == True
            assert err.targetId == 580
            assert err.expectedChecksum == trustedChecksum
            assert err.actualChecksum == node.checksum

            assert err.treat() == True
            assert err.processed == True

        assert err.lock() == True
        assert err.verify_instance_checksum(node, "0" * 64) == False
        with self.assertRaises(PermissionError):
            err.expectedChecksum = "0" * 64

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = InvalidFolderChecksum(**self.baseData)

        try:
            raise err
        except InvalidFolderChecksum as caughtError:
            assert caughtError.id == 7701
            assert caughtError.expectedChecksum == "a" * 64
            assert "expectedChecksum:" in str(caughtError)

        with self.assertRaises(FolderAccessError):
            raise err
        with self.assertRaises(ClassAccessError):
            raise err
        with self.assertRaises(ClassAccessEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(FolderError):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = InvalidFolderChecksum(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = InvalidFolderChecksum.__init_from_dict__(exportedDict)
        fromJsonErr = InvalidFolderChecksum.__init_from_json__(exportedJson)
        fromBytesErr = InvalidFolderChecksum.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, InvalidFolderChecksum)
            assert isinstance(reconstructed, FolderAccessError)
            assert reconstructed.expectedChecksum == sourceErr.expectedChecksum
            assert reconstructed.actualChecksum == sourceErr.actualChecksum

        targetErr = InvalidFolderChecksum(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = InvalidFolderChecksum(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        tamperedDict = transmittedDict.copy()
        tamperedDict["actualChecksum"] = "f" * 64
        tamperedErr = InvalidFolderChecksum(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = InvalidFolderChecksum(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.actualChecksum = "c" * 64
            differences = original.diff(cloneErr)
            assert differences["actualChecksum"] == {"old": "b" * 64, "new": "c" * 64}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidFolderChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="folderAccessError_identity",
            event="invalid folder checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFolderChecksum_identity",
            description="instance of invalid folder checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFolderChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid folder checksum error_identity",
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
                received = InvalidFolderChecksum.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = InvalidFolderChecksum.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = InvalidFolderChecksum(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
