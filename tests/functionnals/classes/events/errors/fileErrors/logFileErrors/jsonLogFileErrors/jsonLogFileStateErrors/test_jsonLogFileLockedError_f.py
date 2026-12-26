"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileLockedError import *

class Test_jsonLogFileLockedError_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFileLockedError

            test scenarios:
                1. JsonLogFileLockedError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (JsonLogFileLockedError, FileStateError, ClassStateError, ClassStateEvent, ClassError, JsonLogFileError, JsonLogFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7201,
            "stateName": "readOnly",
            "oldState": "True",
            "newState": "False",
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
            "targetClassUuid": "locked-error-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 73001,
            "eventType": "jsonLogFileStateError",
            "event": "Operation rejected on locked SensorFile",
            "subEvent": "lockedResourceBlocked",
            "eventCode": 423,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "JsonLogFileLockedError",
            "description": "Json log file locked error notification",
            "extraData": {"operation": "update"},
            "classId": 102,
            "classLevel": 2,
            "classCode": 0x512,
            "className": "JsonLogFileLockedError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json log file locked error class",
            "tags": ["event", "locked", "error"],
            "sourceName": "security_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_json_file_locked_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = JsonLogFileLockedError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonLogFileStateError"
            assert err.stateName == "readOnly"
            assert err.oldState == "True"
            assert err.newState == "False"

            targetInstance = JsonLogFile(id=530, readOnly=True, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 530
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
        err = JsonLogFileLockedError(**self.baseData)

        try:
            raise err
        except JsonLogFileLockedError as caughtError:
            assert caughtError.id == 7201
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
        with self.assertRaises(JsonLogFileError):
            raise err
        with self.assertRaises(JsonLogFileEvent):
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
        sourceErr = JsonLogFileLockedError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = JsonLogFileLockedError.__init_from_dict__(exportedDict)
        fromJsonErr = JsonLogFileLockedError.__init_from_json__(exportedJson)
        fromBytesErr = JsonLogFileLockedError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, JsonLogFileLockedError)
            assert isinstance(reconstructed, FileStateError)
            assert isinstance(reconstructed, JsonLogFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "readOnly"
            assert reconstructed.eventType == "jsonLogFileStateError"

        targetErr = JsonLogFileLockedError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = JsonLogFileLockedError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = JsonLogFileLockedError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "True"
        tamperedErr = JsonLogFileLockedError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFileLockedError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedLock"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "lockedResourceBlocked", "new": "resolvedLock"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileLockedError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateError_identity",
            event="json log file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of json log file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file locked error_identity",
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
                received = JsonLogFileLockedError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = JsonLogFileLockedError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = JsonLogFileLockedError(readOnly=False)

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
        for mother in (JsonFileLockedError, LogFileLockedError, JsonLogFileStateError):
            with self.assertRaises(mother):
                raise JsonLogFileLockedError()


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileLockedError(readOnly=False)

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

                received = JsonLogFileLockedError.__init_from_bytes__(instance.to_bytes())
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
            instance = JsonLogFileLockedError(readOnly=False)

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

                received = JsonLogFileLockedError.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount