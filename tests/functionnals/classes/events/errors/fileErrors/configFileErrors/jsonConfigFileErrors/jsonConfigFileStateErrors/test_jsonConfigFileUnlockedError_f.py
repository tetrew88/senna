"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileUnlockedError import *

class Test_jsonConfigFileUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the JsonConfigFileUnlockedError

            test scenarios:
                1. JsonConfigFileUnlockedError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (JsonConfigFileUnlockedError, FileStateError, ClassStateError, ClassStateEvent, ClassError, JsonConfigFileError, JsonConfigFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7301,
            "stateName": "readOnly",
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
            "targetClassUuid": "unlocked-error-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 74001,
            "eventType": "jsonConfigFileStateError",
            "event": "Operation rejected while SensorFile is unlocked",
            "subEvent": "unlockedResourceBlocked",
            "eventCode": 409,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "JsonConfigFileUnlockedError",
            "description": "Json config file unlocked error notification",
            "extraData": {"operation": "archive"},
            "classId": 103,
            "classLevel": 2,
            "classCode": 0x513,
            "className": "JsonConfigFileUnlockedError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json config file unlocked error class",
            "tags": ["event", "unlocked", "error"],
            "sourceName": "security_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_json_file_unlocked_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = JsonConfigFileUnlockedError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonConfigFileStateError"
            assert err.stateName == "readOnly"
            assert err.oldState == "False"
            assert err.newState == "True"

            targetInstance = JsonConfigFile(id=540, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 540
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
            assert err.update({"subEvent": "auditEscalated", "processed": True}) == True
            assert err.subEvent == "auditEscalated"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = JsonConfigFileUnlockedError(**self.baseData)

        try:
            raise err
        except JsonConfigFileUnlockedError as caughtError:
            assert caughtError.id == 7301
            assert caughtError.stateName == "readOnly"
            assert "stateName: readOnly" in str(caughtError)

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
        sourceErr = JsonConfigFileUnlockedError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = JsonConfigFileUnlockedError.__init_from_dict__(exportedDict)
        fromJsonErr = JsonConfigFileUnlockedError.__init_from_json__(exportedJson)
        fromBytesErr = JsonConfigFileUnlockedError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, JsonConfigFileUnlockedError)
            assert isinstance(reconstructed, FileStateError)
            assert isinstance(reconstructed, JsonConfigFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "readOnly"
            assert reconstructed.eventType == "jsonConfigFileStateError"

        targetErr = JsonConfigFileUnlockedError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = JsonConfigFileUnlockedError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = JsonConfigFileUnlockedError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["oldState"] = "True"
        tamperedErr = JsonConfigFileUnlockedError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonConfigFileUnlockedError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedUnlock"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "unlockedResourceBlocked", "new": "resolvedUnlock"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileUnlockedError(
            stateName="readOnly_identity",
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
            event="json config file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of json config file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file unlocked error_identity",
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
                received = JsonConfigFileUnlockedError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonConfigFileUnlockedError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonConfigFileUnlockedError(readOnly=False)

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
        for mother in (JsonFileUnlockedError, ConfigFileUnlockedError, JsonConfigFileStateError):
            with self.assertRaises(mother):
                raise JsonConfigFileUnlockedError()


    """json scenarios"""
    def test_scenario_real_json_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.json")
            targetFile = JsonConfigFile(filePath=filePath, readOnly=False)
            instance = JsonConfigFileUnlockedError(readOnly=False)

            for content, isValid, rootType, length in [
                ('{"nom": "été", "niveau": 3}', True, "object", 2),
                ('{"nom": ', False, "", -1),
                ('[1, 2, 3]', True, "array", 3),
                ('null', True, "null", -1),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
            instance = JsonConfigFileUnlockedError(readOnly=False)

            for content, isValid, isComplete in [
                ('{"niveau": 3}', True, False),
                ('{"nom": "été", "niveau": 3}', True, True),
                ('["nom"]', False, False),
                ('{"nom": ', False, False),
            ]:
                FileTool.write_file(filePath, content)
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonConfigFileUnlockedError.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetConfigFormat == "json"
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete