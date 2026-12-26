"""extra import"""
import tempfile
import unittest
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileNotConform import *

class Test_jsonLogFileNotConform_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFileNotConform

            test scenarios:
                1. JsonLogFileNotConform lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (JsonLogFileNotConform, ClassNotConform, JsonLogFileError, JsonLogFileEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 6301,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "not-conform-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 64001,
            "eventType": "jsonLogFileError",
            "event": "Conformity check failed on SensorFile",
            "subEvent": "invalidAttributeType",
            "eventCode": 422,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "JsonLogFileNotConform",
            "description": "Json log file not conform error notification",
            "extraData": {"failedAttribute": "priority"},
            "classId": 93,
            "classLevel": 3,
            "classCode": 0x503,
            "className": "JsonLogFileNotConform",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json log file not conform error class",
            "tags": ["event", "not_conform", "error"],
            "sourceName": "conformity_validator",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_json_file_not_conform_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = JsonLogFileNotConform(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonLogFileError"
            assert err.targetId == 42

            targetInstance = JsonLogFile(id=440, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 440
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
            assert err.update({"subEvent": "schemaMismatch", "processed": True}) == True
            assert err.subEvent == "schemaMismatch"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = JsonLogFileNotConform(**self.baseData)

        try:
            raise err
        except JsonLogFileNotConform as caughtError:
            assert caughtError.id == 6301
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

        with self.assertRaises(ClassNotConform):
            raise err
        with self.assertRaises(JsonLogFileError):
            raise err
        with self.assertRaises(JsonLogFileEvent):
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
        sourceErr = JsonLogFileNotConform(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = JsonLogFileNotConform.__init_from_dict__(exportedDict)
        fromJsonErr = JsonLogFileNotConform.__init_from_json__(exportedJson)
        fromBytesErr = JsonLogFileNotConform.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, JsonLogFileNotConform)
            assert isinstance(reconstructed, ClassNotConform)
            assert isinstance(reconstructed, JsonLogFileError)
            assert isinstance(reconstructed, JsonLogFileEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == sourceErr.targetId
            assert reconstructed.eventType == "jsonLogFileError"

        targetErr = JsonLogFileNotConform(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = JsonLogFileNotConform(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = JsonLogFileNotConform(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedErr = JsonLogFileNotConform(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFileNotConform(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedConformity"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "invalidAttributeType", "new": "resolvedConformity"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileNotConform(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            eventType="fileError_identity",
            event="json log file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of json log file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file not conform error_identity",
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
                received = JsonLogFileNotConform.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonLogFileNotConform.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonLogFileNotConform(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_json_and_log_mothers(self):
        for mother in (JsonFileNotConform, LogFileNotConform, JsonLogFileError):
            with self.assertRaises(mother):
                raise JsonLogFileNotConform()


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileNotConform(readOnly=False)

            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", extraData={"zone": "été"}) == True
            validContent = FileTool.read_file(filePath)

            for content, isValid, rootType, length in [
                (validContent, True, "lines", 1),
                (validContent + '{"level": \n', False, "lines", 1),
                (validContent + validContent, True, "lines", 2),
                ("", True, "lines", 0),
            ]:
                assert FileTool.write_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileNotConform.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileNotConform(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert JsonLogFileTool.append_log_entry(filePath, "démarrage réussi", level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileNotConform.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount