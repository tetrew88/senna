"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedRenameConfigFile import *

class Test_failedRenameConfigFile_f(unittest.TestCase):
    """
        functional testing class of the FailedRenameConfigFile

            test scenarios:
                1. FailedRenameConfigFile lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedRenameConfigFile, FileManipulationError, FileManipulationEvent, FileOperationError, FileOperationEvent, ConfigFileError, ConfigFileEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Real file operation on the disk, traced and transmitted
    """

    def setUp(self):
        self.baseData = {
            "id": 10601,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "fileAction": "rename",
            "destinationPath": "data/archive/report.toml",
            "targetFileSize": 100,
            "targetFileName": "report.toml",
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "target-failed-rename-file-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 107001,
            "eventType": "configFileManipulationError",
            "event": "Failed rename config file error on data/report.toml",
            "subEvent": "operationFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedRenameConfigFile",
            "description": "Failed rename config file error notification",
            "extraData": {"origin": "nightly job"},
            "classId": 136,
            "classLevel": 2,
            "classCode": 0x546,
            "className": "FailedRenameConfigFile",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed rename config file error class",
            "tags": ["file", "json", "rename", "error"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_rename_file_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedRenameConfigFile(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "configFileManipulationError"
            assert err.targetFilePath == "data/report.toml"
            assert err.fileAction == "rename"
            assert err.destinationPath == "data/archive/report.toml"

            targetInstance = ConfigFile(id=870, readOnly=False, className="ConfigFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 870
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFileSize == targetInstance.fileSize
            assert err.targetFilePath == targetInstance.filePath
            assert err.targetFileName == targetInstance.fileName
            assert err.targetFileChecksum == targetInstance.fileChecksum

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"targetFilePath": "data/backup.json", "processed": True}) == True
            assert err.targetFilePath == "data/backup.json"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"targetFilePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.targetFilePath = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedRenameConfigFile(**self.baseData)

        try:
            raise err
        except FailedRenameConfigFile as caughtError:
            assert caughtError.id == 10601
            assert caughtError.targetFilePath == "data/report.toml"
            assert "targetFilePath: data/report.toml" in str(caughtError)

        with self.assertRaises(FileManipulationError):
            raise err
        with self.assertRaises(FileManipulationEvent):
            raise err
        with self.assertRaises(FileOperationError):
            raise err
        with self.assertRaises(FileOperationEvent):
            raise err
        with self.assertRaises(ConfigFileError):
            raise err
        with self.assertRaises(ConfigFileEvent):
            raise err
        with self.assertRaises(ClassError):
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
        sourceErr = FailedRenameConfigFile(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedRenameConfigFile.__init_from_dict__(exportedDict)
        fromJsonErr = FailedRenameConfigFile.__init_from_json__(exportedJson)
        fromBytesErr = FailedRenameConfigFile.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedRenameConfigFile)
            assert isinstance(reconstructed, FileManipulationError)
            assert isinstance(reconstructed, FileManipulationEvent)
            assert isinstance(reconstructed, FileOperationError)
            assert isinstance(reconstructed, FileOperationEvent)
            assert isinstance(reconstructed, ConfigFileError)
            assert isinstance(reconstructed, ConfigFileEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFilePath == "data/report.toml"
            assert reconstructed.eventType == "configFileManipulationError"

        targetErr = FailedRenameConfigFile(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedRenameConfigFile(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedRenameConfigFile(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFilePath"] = "forged/path.json"
        tamperedErr = FailedRenameConfigFile(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedRenameConfigFile(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.targetFilePath = "data/moved.json"
            differences = original.diff(cloneErr)
            assert differences["targetFilePath"] == {"old": "data/report.toml", "new": "data/moved.json"}


    """config file scenarios"""
    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            destinationPath = str(Path(directory) / "sous" / "dossier.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.rename_file(filePath, "sous/dossier.json") == False
            targetFile = ConfigFile(filePath=filePath)
            err = FailedRenameConfigFile(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(err.targetFilePath) == True

            received = FailedRenameConfigFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameConfigFile(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="failed rename file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFile_identity",
            description="instance of failed rename config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename config file error_identity",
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
                received = FailedRenameConfigFile.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedRenameConfigFile.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedRenameConfigFile(readOnly=False)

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
        for mother in (FailedRenameFile, ConfigFileManipulationError):
            with self.assertRaises(mother):
                raise FailedRenameConfigFile()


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
                instance = FailedRenameConfigFile(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = FailedRenameConfigFile.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete