"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedAddConfigFileTag import *

class Test_failedAddConfigFileTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddConfigFileTag

            test scenarios:
                1. FailedAddConfigFileTag lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedAddConfigFileTag, FileTagsError, ClassTagsError, ClassTagsEvent, ClassError, ConfigFileError, ConfigFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10901,
            "tagAction": "add",
            "targetTag": "production",
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "failed-add-tag-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 110001,
            "eventType": "configFileTagsError",
            "event": "Failed to add tag production on SensorFile",
            "subEvent": "tagAdditionRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedAddConfigFileTag",
            "description": "Failed add config file tag error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 139,
            "classLevel": 2,
            "classCode": 0x549,
            "className": "FailedAddConfigFileTag",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed add config file tag error class",
            "tags": ["event", "tag", "add", "failed", "error"],
            "sourceName": "tag_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_add_file_tag_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedAddConfigFileTag(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "configFileTagsError"
            assert err.tagAction == "add"
            assert err.targetTag == "production"

            targetInstance = ConfigFile(id=900, readOnly=True, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert targetInstance.add_tag("production") == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 900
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
            assert err.update({"targetTag": "staging", "processed": True}) == True
            assert err.targetTag == "staging"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"targetTag": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.targetTag = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedAddConfigFileTag(**self.baseData)

        try:
            raise err
        except FailedAddConfigFileTag as caughtError:
            assert caughtError.id == 10901
            assert caughtError.targetTag == "production"
            assert "targetTag: production" in str(caughtError)

        with self.assertRaises(FileTagsError):
            raise err
        with self.assertRaises(ClassTagsError):
            raise err
        with self.assertRaises(ClassTagsEvent):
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
        sourceErr = FailedAddConfigFileTag(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedAddConfigFileTag.__init_from_dict__(exportedDict)
        fromJsonErr = FailedAddConfigFileTag.__init_from_json__(exportedJson)
        fromBytesErr = FailedAddConfigFileTag.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedAddConfigFileTag)
            assert isinstance(reconstructed, FileTagsError)
            assert isinstance(reconstructed, ConfigFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetTag == "production"
            assert reconstructed.eventType == "configFileTagsError"

        targetErr = FailedAddConfigFileTag(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedAddConfigFileTag(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedAddConfigFileTag(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTag"] = "forged_tag"
        tamperedErr = FailedAddConfigFileTag(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedAddConfigFileTag(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.targetTag = "archived"
            differences = original.diff(cloneErr)
            assert differences["targetTag"] == {"old": "production", "new": "archived"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddConfigFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            eventType="fileTagsError_identity",
            event="failed add config file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add config file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add config file tag error_identity",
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
                received = FailedAddConfigFileTag.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedAddConfigFileTag.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedAddConfigFileTag(readOnly=False)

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
        for mother in (FailedAddFileTag, ConfigFileTagsError):
            with self.assertRaises(mother):
                raise FailedAddConfigFileTag()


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
                instance = FailedAddConfigFileTag(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = FailedAddConfigFileTag.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete