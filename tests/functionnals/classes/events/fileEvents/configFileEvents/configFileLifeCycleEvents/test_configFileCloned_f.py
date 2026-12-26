"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCloned import *

class Test_configFileCloned_f(unittest.TestCase):
    """
        functional testing class of the ConfigFileCloned

            test scenarios:
                1. ConfigFileCloned lifecycle & dual binding (set_target_from_instance + set_clone_from_instance)
                2. Exception raising & hierarchical catching behavior (ConfigFileCloned, FileLifeCycleEvent, ClassEvent, ConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1301,
            "cloneId": 100,
            "cloneUuid": "clone-instance-uuid-5678",
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "cloned-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 14001,
            "eventType": "configFileLifeCycleEvent",
            "event": "Sensor node instance cloned",
            "subEvent": "nodeDuplicated",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ConfigFileCloned",
            "description": "Config file cloning notification event",
            "extraData": {"deepCopy": True},
            "classId": 37,
            "classLevel": 1,
            "classCode": 0x308,
            "className": "ConfigFileCloned",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Config file cloned event class",
            "tags": ["file", "json", "cloned", "lifecycle"],
            "sourceName": "clone_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_cloned_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ConfigFileCloned(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1301
            assert evt.targetId == 42
            assert evt.cloneId == 100

            originalInstance = ConfigFile(id=50, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            clonedInstance = originalInstance.clone(readOnly=False)
            clonedInstance.id = 51

            assert evt.set_target_from_instance(originalInstance) == True
            assert evt.targetFilePath == originalInstance.filePath
            assert evt.targetFileName == originalInstance.fileName
            assert evt.targetFileSize == originalInstance.fileSize
            assert evt.targetFileChecksum == originalInstance.fileChecksum
            assert evt.set_clone_from_instance(clonedInstance) == True
            assert evt.targetId == 50
            assert evt.targetClassUuid == originalInstance.uuid
            assert evt.cloneId == 51
            assert evt.cloneUuid == clonedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"cloneId": 52, "processed": True}) == True
            assert evt.cloneId == 52
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(originalInstance) == False
        assert evt.set_clone_from_instance(clonedInstance) == False
        assert evt.update({"cloneId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.cloneId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ConfigFileCloned(**self.baseData)

        try:
            raise evt
        except ConfigFileCloned as caughtEvent:
            assert caughtEvent.id == 1301
            assert caughtEvent.cloneId == 100
            assert caughtEvent.targetId == 42
            assert "cloneId: 100" in str(caughtEvent)

        with self.assertRaises(FileLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassLifeCycleEvent):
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
        sourceEvt = ConfigFileCloned(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ConfigFileCloned.__init_from_dict__(exportedDict)
        fromJsonEvt = ConfigFileCloned.__init_from_json__(exportedJson)
        fromBytesEvt = ConfigFileCloned.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ConfigFileCloned)
            assert isinstance(reconstructed, FileLifeCycleEvent)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ConfigFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.cloneId == sourceEvt.cloneId
            assert reconstructed.cloneUuid == sourceEvt.cloneUuid
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ConfigFileCloned(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ConfigFileCloned(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ConfigFileCloned(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["cloneId"] = 999
        tamperedEvt = ConfigFileCloned(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ConfigFileCloned(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.cloneId = 200
            cloneEvt.cloneUuid = "modified-clone-uuid"
            differences = original.diff(cloneEvt)
            assert differences["cloneId"] == {"old": 100, "new": 200}
            assert differences["cloneUuid"] == {"old": "clone-instance-uuid-5678", "new": "modified-clone-uuid"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="config file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of config file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file cloned event_identity",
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
                received = ConfigFileCloned.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ConfigFileCloned.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ConfigFileCloned(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_config_mothers(self):
        for mother in (FileCloned, ConfigFileLifeCycleEvent):
            with self.assertRaises(mother):
                raise ConfigFileCloned()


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
                instance = ConfigFileCloned(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = ConfigFileCloned.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete