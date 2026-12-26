"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderListed import *

class Test_folderListed_f(unittest.TestCase):
    """
        functional testing class of the FolderListed

            test scenarios:
                1. FolderListed lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderListed, FolderAccessEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3801,
            "accessorName": "admin_cli",
            "accessType": "list",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "readed-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 39001,
            "eventType": "folderAccessEvent",
            "event": "Sensor node read via CLI",
            "subEvent": "contentRead",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderListed",
            "description": "Folder listeding notification event",
            "extraData": {"method": "__repr__"},
            "classId": 62,
            "classLevel": 1,
            "classCode": 0x333,
            "className": "FolderListed",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder listed event class",
            "tags": ["folder", "listed", "access"],
            "sourceName": "access_auditor",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_listed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderListed(**self.baseData)
            assert evt.isConform == True
            assert evt.accessorName == "admin_cli"
            assert evt.accessType == "list"

            targetInstance = Folder(id=260, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            _ = repr(targetInstance)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.targetId == 260
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"accessorName": "supervisor_ui", "processed": True}) == True
            assert evt.accessorName == "supervisor_ui"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.accessorName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderListed(**self.baseData)

        try:
            raise evt
        except FolderListed as caughtEvent:
            assert caughtEvent.id == 3801
            assert caughtEvent.accessType == "list"
            assert "accessType: list" in str(caughtEvent)

        with self.assertRaises(FolderAccessEvent):
            raise evt
        with self.assertRaises(ClassAccessEvent):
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
        sourceEvt = FolderListed(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderListed.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderListed.__init_from_json__(exportedJson)
        fromBytesEvt = FolderListed.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderListed)
            assert isinstance(reconstructed, FolderAccessEvent)
            assert isinstance(reconstructed, ClassAccessEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == sourceEvt.accessorName
            assert reconstructed.accessType == "list"

        targetEvt = FolderListed(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderListed(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderListed(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "rogue_inspector"
        tamperedEvt = FolderListed(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderListed(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.accessorName = "web_dashboard"
            differences = original.diff(cloneEvt)
            assert differences["accessorName"] == {"old": "admin_cli", "new": "web_dashboard"}


    """folder scenarios"""
    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            assert FolderTool.get_folder_files(folderPath) == [str(Path(targetFolder.folderPath, "data.txt"))]
            evt = FolderListed(accessorName="FolderTool", readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True

            received = FolderListed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "list"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == targetFolder.folderSize


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderListed(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="folderAccessEvent_identity",
            event="folder listed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderListed_identity",
            description="instance of folder listed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderListed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder listed event_identity",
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
                received = FolderListed.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderListed.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderListed(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
