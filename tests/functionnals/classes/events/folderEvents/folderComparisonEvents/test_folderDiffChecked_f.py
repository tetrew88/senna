"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderDiffChecked import *

class Test_folderDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the FolderDiffChecked

            test scenarios:
                1. FolderDiffChecked lifecycle & automated comparison via compare_instances()
                2. Exception raising & hierarchical catching behavior (FolderDiffChecked, FolderComparisonEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3201,
            "differences": {"priority": {"old": 1, "new": 3}},
            "isEqual": False,
            "comparedId": 43,
            "comparedClassUuid": "compared-diff-uuid-5678",
            "comparedClassName": "SensorFolder",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "primary-diff-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 33001,
            "eventType": "folderComparisonEvent",
            "event": "Sensor node diff checked",
            "subEvent": "stateDivergenceDetected",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderDiffChecked",
            "description": "Folder diff check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 56,
            "classLevel": 1,
            "classCode": 0x327,
            "className": "FolderDiffChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder diff checked event class",
            "tags": ["folder", "diff", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_diff_checked_lifecycle_and_compare_instances(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderDiffChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = Folder(id=70, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.compare_instances(instA, instB) == True
            assert evt.targetFolderPath == instA.folderPath
            assert evt.targetFolderName == instA.folderName
            assert evt.targetFolderSize == instA.folderSize
            assert evt.targetFolderFileCount == instA.folderFileCount
            assert evt.isEqual == True
            assert evt.differences == {}
            assert evt.targetId == 70
            assert evt.comparedId == 70

            instB.priority = 3
            assert evt.compare_instances(instA, instB) == True
            assert evt.isEqual == False
            assert evt.differences["priority"] == {"old": 1, "new": 3}

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.compare_instances(instA, instB) == False
        with self.assertRaises(PermissionError):
            evt.isEqual = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderDiffChecked(**self.baseData)

        try:
            raise evt
        except FolderDiffChecked as caughtEvent:
            assert caughtEvent.id == 3201
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(FolderComparisonEvent):
            raise evt
        with self.assertRaises(ClassComparisonEvent):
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
        sourceEvt = FolderDiffChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderDiffChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderDiffChecked.__init_from_json__(exportedJson)
        fromBytesEvt = FolderDiffChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderDiffChecked)
            assert isinstance(reconstructed, FolderComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.differences == sourceEvt.differences
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = FolderDiffChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderDiffChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderDiffChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = FolderDiffChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderDiffChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isEqual = True
            cloneEvt.differences = {}
            differences = original.diff(cloneEvt)
            assert differences["isEqual"] == {"old": False, "new": True}
            assert differences["differences"] == {
                "old": {"priority": {"old": 1, "new": 3}},
                "new": {}
            }


    """folder scenarios"""
    def test_scenario_real_folders_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")
            oldFolder = Folder(folderPath=folderPath, includeContent=True)
            Path(folderPath, "ajouté.txt").write_bytes(b"nouveau")
            newFolder = Folder(folderPath=folderPath, includeContent=True)

            evt = FolderDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFolder, newFolder) == True
            assert evt.isEqual == False
            assert evt.differences["folderSize"] == {"old": oldFolder.folderSize, "new": newFolder.folderSize}
            assert evt.differences["folderFileCount"] == {"old": oldFolder.folderFileCount, "new": newFolder.folderFileCount}
            assert evt.targetFolderPath == oldFolder.folderPath

            received = FolderDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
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
            eventType="folderComparisonEvent_identity",
            event="folder diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDiffChecked_identity",
            description="instance of folder diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder diff checked event_identity",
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
                received = FolderDiffChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderDiffChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderDiffChecked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    def test_scenario_source_data_reused_after_differences(self):
        data = {"audit": {"history": [1]}}
        first = FolderDiffChecked(differences=data, readOnly=False)
        data["audit"]["history"].append(2)
        second = FolderDiffChecked(differences=data, readOnly=False)

        assert first.differences != second.differences
