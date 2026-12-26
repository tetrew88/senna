"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedResetConfigFileTimeToLive import *

class Test_failedResetConfigFileTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetConfigFileTimeToLive

            test scenarios:
                1. FailedResetConfigFileTimeToLive lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedResetConfigFileTimeToLive, FileLifeCycleError, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, ConfigFileError, ConfigFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9301,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "failed-reset-ttl-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 94001,
            "eventType": "configFileLifeCycleError",
            "event": "Failed to reset timeToLive on SensorFile",
            "subEvent": "ttlResetRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedResetConfigFileTimeToLive",
            "description": "Failed reset config file time to live error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 123,
            "classLevel": 2,
            "classCode": 0x533,
            "className": "FailedResetConfigFileTimeToLive",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed reset config file time to live error class",
            "tags": ["event", "ttl", "reset", "failed", "error"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_reset_file_ttl_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedResetConfigFileTimeToLive(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "configFileLifeCycleError"
            assert err.targetId == 42

            targetInstance = ConfigFile(id=740, readOnly=True, timeToLive=60, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert targetInstance.reset_timeToLive() == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 740
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFilePath == targetInstance.filePath
            assert err.targetFileName == targetInstance.fileName
            assert err.targetFileSize == targetInstance.fileSize
            assert err.targetFileChecksum == targetInstance.fileChecksum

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
        err = FailedResetConfigFileTimeToLive(**self.baseData)

        try:
            raise err
        except FailedResetConfigFileTimeToLive as caughtError:
            assert caughtError.id == 9301
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

        with self.assertRaises(FileLifeCycleError):
            raise err
        with self.assertRaises(ClassLifeCycleError):
            raise err
        with self.assertRaises(ClassLifeCycleEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(ConfigFileError):
            raise err
        with self.assertRaises(ConfigFileEvent):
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
        sourceErr = FailedResetConfigFileTimeToLive(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedResetConfigFileTimeToLive.__init_from_dict__(exportedDict)
        fromJsonErr = FailedResetConfigFileTimeToLive.__init_from_json__(exportedJson)
        fromBytesErr = FailedResetConfigFileTimeToLive.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedResetConfigFileTimeToLive)
            assert isinstance(reconstructed, FileLifeCycleError)
            assert isinstance(reconstructed, ConfigFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "configFileLifeCycleError"

        targetErr = FailedResetConfigFileTimeToLive(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedResetConfigFileTimeToLive(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedResetConfigFileTimeToLive(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = FailedResetConfigFileTimeToLive(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedResetConfigFileTimeToLive(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTtlReset"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "ttlResetRejected", "new": "resolvedTtlReset"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedResetConfigFileTimeToLive(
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
            eventType="fileLifeCycleError_identity",
            event="failed reset config file time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedResetFileTimeToLive_identity",
            description="instance of failed reset config file time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedResetFileTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed reset config file time to live error_identity",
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
                received = FailedResetConfigFileTimeToLive.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedResetConfigFileTimeToLive.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedResetConfigFileTimeToLive(readOnly=False)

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
        for mother in (FailedResetFileTimeToLive, ConfigFileLifeCycleError):
            with self.assertRaises(mother):
                raise FailedResetConfigFileTimeToLive()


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
                instance = FailedResetConfigFileTimeToLive(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = FailedResetConfigFileTimeToLive.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete