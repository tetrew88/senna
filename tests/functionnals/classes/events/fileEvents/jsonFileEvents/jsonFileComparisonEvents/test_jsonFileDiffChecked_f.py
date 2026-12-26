"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileDiffChecked import *

class Test_jsonFileDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the JsonFileDiffChecked

            test scenarios:
                1. JsonFileDiffChecked lifecycle & automated comparison via compare_instances()
                2. Exception raising & hierarchical catching behavior (JsonFileDiffChecked, FileComparisonEvent, ClassEvent, JsonFileEvent, Event, Exception)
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
            "comparedClassName": "SensorFile",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/report.json",
            "targetFileName": "report.json",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "primary-diff-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 33001,
            "eventType": "jsonFileComparisonEvent",
            "event": "Sensor node diff checked",
            "subEvent": "stateDivergenceDetected",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonFileDiffChecked",
            "description": "Json json file diff check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 56,
            "classLevel": 1,
            "classCode": 0x327,
            "className": "JsonFileDiffChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json json file diff checked event class",
            "tags": ["file", "json", "diff", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_diff_checked_lifecycle_and_compare_instances(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonFileDiffChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = JsonFile(id=70, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.compare_instances(instA, instB) == True
            assert evt.targetFilePath == instA.filePath
            assert evt.targetFileName == instA.fileName
            assert evt.targetFileSize == instA.fileSize
            assert evt.targetFileChecksum == instA.fileChecksum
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
        evt = JsonFileDiffChecked(**self.baseData)

        try:
            raise evt
        except JsonFileDiffChecked as caughtEvent:
            assert caughtEvent.id == 3201
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(FileComparisonEvent):
            raise evt
        with self.assertRaises(ClassComparisonEvent):
            raise evt
        with self.assertRaises(JsonFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = JsonFileDiffChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonFileDiffChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonFileDiffChecked.__init_from_json__(exportedJson)
        fromBytesEvt = JsonFileDiffChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonFileDiffChecked)
            assert isinstance(reconstructed, FileComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, JsonFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.differences == sourceEvt.differences
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = JsonFileDiffChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonFileDiffChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonFileDiffChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = JsonFileDiffChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonFileDiffChecked(**self.baseData)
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


    """json file scenarios"""
    def test_scenario_real_files_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')
            oldFile = JsonFile(filePath=filePath)
            FileTool.append_file(filePath, " ajouté")
            newFile = JsonFile(filePath=filePath)

            evt = JsonFileDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFile, newFile) == True
            assert evt.isEqual == False
            assert evt.differences["fileSize"] == {"old": oldFile.fileSize, "new": newFile.fileSize}
            assert evt.differences["fileChecksum"] == {"old": oldFile.fileChecksum, "new": newFile.fileChecksum}
            assert evt.targetFilePath == oldFile.filePath

            received = JsonFileDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileComparisonEvent_identity",
            event="json file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of json file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file diff checked event_identity",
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
                received = JsonFileDiffChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonFileDiffChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonFileDiffChecked(readOnly=False)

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
        first = JsonFileDiffChecked(differences=data, readOnly=False)
        data["audit"]["history"].append(2)
        second = JsonFileDiffChecked(differences=data, readOnly=False)

        assert first.differences != second.differences


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_json_mothers(self):
        for mother in (FileDiffChecked, JsonFileComparisonEvent,):
            with self.assertRaises(mother):
                raise JsonFileDiffChecked()


    """json scenarios"""
    def test_scenario_real_json_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonFile(filePath=filePath, readOnly=False)
            instance = JsonFileDiffChecked(readOnly=False)

            for content, isValid, rootType, length in [
                ('{"nom": "été", "niveau": 3}', True, "object", 2),
                ('{"nom": ', False, "", -1),
                ('[1, 2, 3]', True, "array", 3),
                ('null', True, "null", -1),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonFileDiffChecked.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length
