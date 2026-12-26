"""extra import"""
import tempfile
import unittest
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedActivateJsonConfigFile import *

class Test_failedActivateJsonConfigFile_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateJsonConfigFile

            test scenarios:
                1. FailedActivateJsonConfigFile lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedActivateJsonConfigFile, FileStateError, ClassStateError, ClassStateEvent, ClassError, JsonConfigFileError, JsonConfigFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6701,
            "stateName": "isActive",
            "oldState": "False",
            "newState": "True",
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
            "targetClassUuid": "failed-activate-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 68001,
            "eventType": "jsonConfigFileStateError",
            "event": "Failed to activate SensorFile",
            "subEvent": "activateRejected",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedActivateJsonConfigFile",
            "description": "Failed activate json config file error notification",
            "extraData": {"reason": "readOnly_locked"},
            "classId": 97,
            "classLevel": 2,
            "classCode": 0x507,
            "className": "FailedActivateJsonConfigFile",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed activate json config file error class",
            "tags": ["event", "activate", "failed", "error"],
            "sourceName": "lifecycle_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_activate_file_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedActivateJsonConfigFile(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonConfigFileStateError"
            assert err.stateName == "isActive"
            assert err.oldState == "False"
            assert err.newState == "True"

            targetInstance = JsonConfigFile(id=480, readOnly=True, isActive=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert targetInstance.activate() == False
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 480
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
        err = FailedActivateJsonConfigFile(**self.baseData)

        try:
            raise err
        except FailedActivateJsonConfigFile as caughtError:
            assert caughtError.id == 6701
            assert caughtError.stateName == "isActive"
            assert "stateName: isActive" in str(caughtError)

        with self.assertRaises(FileStateError):
            raise err
        with self.assertRaises(ClassStateError):
            raise err
        with self.assertRaises(ClassStateEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(JsonConfigFileError):
            raise err
        with self.assertRaises(JsonConfigFileEvent):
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
        sourceErr = FailedActivateJsonConfigFile(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedActivateJsonConfigFile.__init_from_dict__(exportedDict)
        fromJsonErr = FailedActivateJsonConfigFile.__init_from_json__(exportedJson)
        fromBytesErr = FailedActivateJsonConfigFile.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedActivateJsonConfigFile)
            assert isinstance(reconstructed, FileStateError)
            assert isinstance(reconstructed, JsonConfigFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isActive"
            assert reconstructed.eventType == "jsonConfigFileStateError"

        targetErr = FailedActivateJsonConfigFile(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedActivateJsonConfigFile(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedActivateJsonConfigFile(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["oldState"] = "True"
        tamperedErr = FailedActivateJsonConfigFile(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedActivateJsonConfigFile(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedActivation"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "activateRejected", "new": "resolvedActivation"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateJsonConfigFile(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed activate file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateFile_identity",
            description="instance of failed activate json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate json config file error_identity",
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
                received = FailedActivateJsonConfigFile.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedActivateJsonConfigFile.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedActivateJsonConfigFile(readOnly=False)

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
        for mother in (FailedActivateJsonFile, FailedActivateConfigFile, JsonConfigFileStateError):
            with self.assertRaises(mother):
                raise FailedActivateJsonConfigFile()


    """json scenarios"""
    def test_scenario_real_json_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, readOnly=False)
            instance = FailedActivateJsonConfigFile(readOnly=False)

            for content, isValid, rootType, length in [
                ('{"nom": "été", "niveau": 3}', True, "object", 2),
                ('{"nom": ', False, "", -1),
                ('[1, 2, 3]', True, "array", 3),
                ('null', True, "null", -1),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = FailedActivateJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
            instance = FailedActivateJsonConfigFile(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = FailedActivateJsonConfigFile.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "json"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete