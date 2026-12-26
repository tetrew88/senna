"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileMetadataEvent import *

class Test_configFileMetadataEvent_f(unittest.TestCase):
    """
        functional testing class of the ConfigFileMetadataEvent

            test scenarios:
                1. ConfigFileMetadataEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ConfigFileMetadataEvent, ClassEvent, ConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2601,
            "metadataField": "extraData",
            "modifiedKeys": ["firmwareVersion", "calibrationDate"],
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "metadata-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 27001,
            "eventType": "configFileMetadataEvent",
            "event": "Sensor node metadata updated",
            "subEvent": "extraDataModified",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ConfigFileMetadataEvent",
            "description": "Config file metadata base event",
            "extraData": {"operator": "admin"},
            "classId": 50,
            "classLevel": 1,
            "classCode": 0x321,
            "className": "ConfigFileMetadataEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Config file metadata event class",
            "tags": ["file", "json", "metadata", "audit"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_metadata_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ConfigFileMetadataEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "extraData"
            assert evt.modifiedKeys == ["firmwareVersion", "calibrationDate"]
            assert evt.targetId == 42

            targetInstance = ConfigFile(id=185, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            targetInstance.extraData = {"zone": "living_room", "offset": -0.5}
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 185
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"metadataField": "description", "modifiedKeys": [], "processed": True}) == True
            assert evt.metadataField == "description"
            assert evt.modifiedKeys == []
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ConfigFileMetadataEvent(**self.baseData)

        try:
            raise evt
        except ConfigFileMetadataEvent as caughtEvent:
            assert caughtEvent.id == 2601
            assert caughtEvent.metadataField == "extraData"
            assert "metadataField: extraData" in str(caughtEvent)

        with self.assertRaises(ClassMetadataEvent):
            raise evt
        with self.assertRaises(ConfigFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ConfigFileMetadataEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ConfigFileMetadataEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ConfigFileMetadataEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ConfigFileMetadataEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ConfigFileMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, ConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == sourceEvt.metadataField
            assert reconstructed.modifiedKeys == sourceEvt.modifiedKeys

        targetEvt = ConfigFileMetadataEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ConfigFileMetadataEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ConfigFileMetadataEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["metadataField"] = "tamperedField"
        tamperedEvt = ConfigFileMetadataEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ConfigFileMetadataEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.metadataField = "sourceName"
            cloneEvt.modifiedKeys = ["source"]
            differences = original.diff(cloneEvt)
            assert differences["metadataField"] == {"old": "extraData", "new": "sourceName"}
            assert differences["modifiedKeys"] == {"old": ["firmwareVersion", "calibrationDate"], "new": ["source"]}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="config file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of config file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file metadata event_identity",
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
                received = ConfigFileMetadataEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ConfigFileMetadataEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ConfigFileMetadataEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    def test_scenario_source_data_reused_after_modifiedKeys(self):
        data = ["description"]
        first = ConfigFileMetadataEvent(modifiedKeys=data, readOnly=False)
        data.append("intrus")
        second = ConfigFileMetadataEvent(modifiedKeys=data, readOnly=False)

        assert first.modifiedKeys != second.modifiedKeys


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_config_mothers(self):
        for mother in (FileMetadataEvent, ConfigFileEvent):
            with self.assertRaises(mother):
                raise ConfigFileMetadataEvent()


    """config scenarios"""
    def test_scenario_real_config_in_each_format(self):
        with tempfile.TemporaryDirectory() as directory:
            for fileName, content, configFormat, isValid, isComplete in [
                ("réglages été.json", '{"nom": "été", "niveau": 3}', "json", True, True),
                ("réglages été.ini", "[nom]\nvaleur = été\n", "ini", True, True),
                ("réglages été.toml", "nom = ", "toml", False, False),
                (".env", "NOM=été\n", "env", True, False),
                ("réglages été.yaml", "nom: été\n", "yaml", False, False),
            ]:
                filePath = str(Path(directory) / fileName)
                FileTool.write_file(filePath, content)
                targetFile = ConfigFile(filePath=filePath, configRequiredKeys=["nom"])
                instance = ConfigFileMetadataEvent(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = ConfigFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete