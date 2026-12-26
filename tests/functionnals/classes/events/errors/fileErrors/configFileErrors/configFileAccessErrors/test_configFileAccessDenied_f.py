"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessDenied import *

class Test_configFileAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the ConfigFileAccessDenied

            test scenarios:
                1. ConfigFileAccessDenied lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (ConfigFileAccessDenied, FileAccessError, ClassAccessError, ClassAccessEvent, ClassError, ConfigFileError, ConfigFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7901,
            "accessorName": "guest_worker",
            "accessType": "read",
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/report.toml",
            "targetFileName": "report.toml",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "access-denied-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 80001,
            "eventType": "configFileAccessError",
            "event": "Access denied to SensorFile",
            "subEvent": "permissionRejected",
            "eventCode": 403,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "ConfigFileAccessDenied",
            "description": "Config file access denied error notification",
            "extraData": {"requiredRole": "admin"},
            "classId": 109,
            "classLevel": 3,
            "classCode": 0x519,
            "className": "ConfigFileAccessDenied",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Config file access denied error class",
            "tags": ["event", "access", "denied", "error"],
            "sourceName": "acl_guard",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_json_file_access_denied_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = ConfigFileAccessDenied(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "configFileAccessError"
            assert err.accessorName == "guest_worker"
            assert err.accessType == "read"

            targetInstance = ConfigFile(id=600, readOnly=True, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 600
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
            assert err.update({"subEvent": "securityAlertRaised", "processed": True}) == True
            assert err.subEvent == "securityAlertRaised"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.accessorName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = ConfigFileAccessDenied(**self.baseData)

        try:
            raise err
        except ConfigFileAccessDenied as caughtError:
            assert caughtError.id == 7901
            assert caughtError.accessorName == "guest_worker"
            assert "accessorName: guest_worker" in str(caughtError)

        with self.assertRaises(FileAccessError):
            raise err
        with self.assertRaises(ClassAccessError):
            raise err
        with self.assertRaises(ClassAccessEvent):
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
        sourceErr = ConfigFileAccessDenied(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = ConfigFileAccessDenied.__init_from_dict__(exportedDict)
        fromJsonErr = ConfigFileAccessDenied.__init_from_json__(exportedJson)
        fromBytesErr = ConfigFileAccessDenied.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, ConfigFileAccessDenied)
            assert isinstance(reconstructed, FileAccessError)
            assert isinstance(reconstructed, ConfigFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "guest_worker"
            assert reconstructed.eventType == "configFileAccessError"

        targetErr = ConfigFileAccessDenied(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = ConfigFileAccessDenied(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = ConfigFileAccessDenied(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_worker"
        tamperedErr = ConfigFileAccessDenied(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ConfigFileAccessDenied(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "accessGrantedAfterReview"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "permissionRejected", "new": "accessGrantedAfterReview"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessError_identity",
            event="config file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of config file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file access denied error_identity",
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
                received = ConfigFileAccessDenied.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ConfigFileAccessDenied.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ConfigFileAccessDenied(readOnly=False)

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
        for mother in (FileAccessDenied, ConfigFileAccessError):
            with self.assertRaises(mother):
                raise ConfigFileAccessDenied()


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
                instance = ConfigFileAccessDenied(readOnly=False)
                assert instance.set_target_from_file(targetFile) == True

                received = ConfigFileAccessDenied.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetConfigFormat == configFormat
                assert received.targetConfigIsValid == isValid
                assert received.targetConfigIsComplete == isComplete