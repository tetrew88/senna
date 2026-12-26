"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsUpdated import *

class Test_jsonConfigFileTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTagsUpdated

            test scenarios:
                1. JsonConfigFileTagsUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (JsonConfigFileTagsUpdated, FileTagsEvent, ClassEvent, JsonConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3401,
            "tagAction": "updated",
            "targetTag": "production",
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.json",
            "targetFileName": "report.json",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "tags-updated-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 35001,
            "eventType": "jsonConfigFileTagsEvent",
            "event": "Sensor node tags updated",
            "subEvent": "tagsReplaced",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonConfigFileTagsUpdated",
            "description": "Json config file tags update notification event",
            "extraData": {"newTags": ["production", "v2"]},
            "classId": 58,
            "classLevel": 1,
            "classCode": 0x329,
            "className": "JsonConfigFileTagsUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json config file tags updated event class",
            "tags": ["file", "json", "tags", "updated"],
            "sourceName": "tag_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_tags_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonConfigFileTagsUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.tagAction == "updated"
            assert evt.targetTag == "production"

            targetInstance = JsonConfigFile(id=220, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            targetInstance.tags = ["production", "v2"]
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 220
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetTag": "v2", "processed": True}) == True
            assert evt.targetTag == "v2"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetTag": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetTag = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = JsonConfigFileTagsUpdated(**self.baseData)

        try:
            raise evt
        except JsonConfigFileTagsUpdated as caughtEvent:
            assert caughtEvent.id == 3401
            assert caughtEvent.tagAction == "updated"
            assert "tagAction: updated" in str(caughtEvent)

        with self.assertRaises(FileTagsEvent):
            raise evt
        with self.assertRaises(ClassTagsEvent):
            raise evt
        with self.assertRaises(JsonConfigFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = JsonConfigFileTagsUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonConfigFileTagsUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonConfigFileTagsUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = JsonConfigFileTagsUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonConfigFileTagsUpdated)
            assert isinstance(reconstructed, FileTagsEvent)
            assert isinstance(reconstructed, ClassTagsEvent)
            assert isinstance(reconstructed, JsonConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.tagAction == "updated"
            assert reconstructed.targetTag == sourceEvt.targetTag

        targetEvt = JsonConfigFileTagsUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonConfigFileTagsUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonConfigFileTagsUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "tampered_tag"
        tamperedEvt = JsonConfigFileTagsUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonConfigFileTagsUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTag = "staging"
            differences = original.diff(cloneEvt)
            assert differences["targetTag"] == {"old": "production", "new": "staging"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            eventType="fileTagsEvent_identity",
            event="json config file tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsUpdated_identity",
            description="instance of json config file tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file tags updated event_identity",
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
                received = JsonConfigFileTagsUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonConfigFileTagsUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonConfigFileTagsUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_json_and_config_mothers(self):
        for mother in (JsonFileTagsUpdated, ConfigFileTagsUpdated, JsonConfigFileTagsEvent):
            with self.assertRaises(mother):
                raise JsonConfigFileTagsUpdated()


    """json scenarios"""
    def test_scenario_real_json_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, readOnly=False)
            instance = JsonConfigFileTagsUpdated(readOnly=False)

            for content, isValid, rootType, length in [
                ('{"nom": "été", "niveau": 3}', True, "object", 2),
                ('{"nom": ', False, "", -1),
                ('[1, 2, 3]', True, "array", 3),
                ('null', True, "null", -1),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """config scenarios"""
    def test_scenario_real_config_completed_then_broken(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            instance = JsonConfigFileTagsUpdated(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "json"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete