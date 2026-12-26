"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFilePriorityChanged import *

class Test_configFilePriorityChanged_f(unittest.TestCase):
    """
        functional testing class of the ConfigFilePriorityChanged

            test scenarios:
                1. ConfigFilePriorityChanged lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ConfigFilePriorityChanged, FileStateChanged, FileStateEvent, ClassEvent, ConfigFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3001,
            "stateName": "priority",
            "oldState": "0",
            "newState": "3",
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "priority-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 31001,
            "eventType": "configFileStateEvent",
            "event": "Sensor node priority escalated",
            "subEvent": "priorityEscalated",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ConfigFilePriorityChanged",
            "description": "Config file priority change notification event",
            "extraData": {"reason": "critical_alert"},
            "classId": 54,
            "classLevel": 1,
            "classCode": 0x325,
            "className": "ConfigFilePriorityChanged",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Config file priority changed event class",
            "tags": ["file", "json", "priority", "state"],
            "sourceName": "priority_scheduler",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_json_file_priority_changed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ConfigFilePriorityChanged(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "priority"
            assert evt.oldState == "0"
            assert evt.newState == "3"

            targetInstance = ConfigFile(id=210, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__, priority=1)
            oldPriority = str(targetInstance.priority)
            targetInstance.priority = 3
            newPriority = str(targetInstance.priority)

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.update({"oldState": oldPriority, "newState": newPriority}) == True
            assert evt.targetId == 210
            assert evt.oldState == "1"
            assert evt.newState == "3"

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newState": "0"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "0"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ConfigFilePriorityChanged(**self.baseData)

        try:
            raise evt
        except ConfigFilePriorityChanged as caughtEvent:
            assert caughtEvent.id == 3001
            assert caughtEvent.stateName == "priority"
            assert "stateName: priority" in str(caughtEvent)

        with self.assertRaises(FileStateChanged):
            raise evt
        with self.assertRaises(FileStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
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
        sourceEvt = ConfigFilePriorityChanged(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ConfigFilePriorityChanged.__init_from_dict__(exportedDict)
        fromJsonEvt = ConfigFilePriorityChanged.__init_from_json__(exportedJson)
        fromBytesEvt = ConfigFilePriorityChanged.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ConfigFilePriorityChanged)
            assert isinstance(reconstructed, FileStateChanged)
            assert isinstance(reconstructed, FileStateEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "priority"
            assert reconstructed.oldState == "0"
            assert reconstructed.newState == "3"

        targetEvt = ConfigFilePriorityChanged(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ConfigFilePriorityChanged(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ConfigFilePriorityChanged(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "0"
        tamperedEvt = ConfigFilePriorityChanged(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ConfigFilePriorityChanged(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newState = "2"
            differences = original.diff(cloneEvt)
            assert differences["newState"] == {"old": "3", "new": "2"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFilePriorityChanged(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            eventType="fileStateEvent_identity",
            event="config file priority changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePriorityChanged_identity",
            description="instance of config file priority changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file priority changed event_identity",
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
                received = ConfigFilePriorityChanged.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ConfigFilePriorityChanged.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ConfigFilePriorityChanged(readOnly=False)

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
        for mother in (FilePriorityChanged, ConfigFileStateChanged):
            with self.assertRaises(mother):
                raise ConfigFilePriorityChanged()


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
                instance = ConfigFilePriorityChanged(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = ConfigFilePriorityChanged.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete