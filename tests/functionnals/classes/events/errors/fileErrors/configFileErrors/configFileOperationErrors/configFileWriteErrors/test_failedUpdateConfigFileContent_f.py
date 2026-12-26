"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedUpdateConfigFileContent import *

class Test_failedUpdateConfigFileContent_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileContent

            test scenarios:
                1. FailedUpdateConfigFileContent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedUpdateConfigFileContent, ConfigFileWriteError, FileWriteEvent, FileOperationError, FileOperationEvent, ConfigFileError, ConfigFileEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Real file operation on the disk, traced and transmitted
    """

    def setUp(self):
        self.baseData = {
            "id": 10601,
            "modifiedKeys": ["name", "level"],
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "fileAction": "update",
            "targetFileSize": 100,
            "targetFileName": "report.toml",
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "target-failed-write-file-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 107001,
            "eventType": "configFileWriteError",
            "event": "Failed write config file error on data/report.toml",
            "subEvent": "operationFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedUpdateConfigFileContent",
            "description": "Failed write config file error notification",
            "extraData": {"origin": "nightly job"},
            "classId": 136,
            "classLevel": 2,
            "classCode": 0x546,
            "className": "FailedUpdateConfigFileContent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed write config file error class",
            "tags": ["file", "json", "write", "error"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_write_file_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedUpdateConfigFileContent(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "configFileWriteError"
            assert err.targetFilePath == "data/report.toml"
            assert err.fileAction == "update"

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
        err = FailedUpdateConfigFileContent(**self.baseData)

        try:
            raise err
        except FailedUpdateConfigFileContent as caughtError:
            assert caughtError.id == 10601
            assert caughtError.targetFilePath == "data/report.toml"
            assert "targetFilePath: data/report.toml" in str(caughtError)

        with self.assertRaises(ConfigFileWriteError):
            raise err
        with self.assertRaises(FileWriteEvent):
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
        sourceErr = FailedUpdateConfigFileContent(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedUpdateConfigFileContent.__init_from_dict__(exportedDict)
        fromJsonErr = FailedUpdateConfigFileContent.__init_from_json__(exportedJson)
        fromBytesErr = FailedUpdateConfigFileContent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedUpdateConfigFileContent)
            assert isinstance(reconstructed, ConfigFileWriteError)
            assert isinstance(reconstructed, FileWriteEvent)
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
            assert reconstructed.eventType == "configFileWriteError"

        targetErr = FailedUpdateConfigFileContent(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedUpdateConfigFileContent(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedUpdateConfigFileContent(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFilePath"] = "forged/path.json"
        tamperedErr = FailedUpdateConfigFileContent(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedUpdateConfigFileContent(**self.baseData)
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



    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFileContent(
            modifiedKeys=["_identity"],
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of failed update config file content error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file content error_identity",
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
                received = FailedUpdateConfigFileContent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedUpdateConfigFileContent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedUpdateConfigFileContent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_config_mothers(self):
        for mother in (ConfigFileWriteError,):
            with self.assertRaises(mother):
                raise FailedUpdateConfigFileContent()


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
                instance = FailedUpdateConfigFileContent(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = FailedUpdateConfigFileContent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete


    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4}
            FileTool.write_file(filePath, '{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateConfigFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(ConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == False
            assert FailedUpdateConfigFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]