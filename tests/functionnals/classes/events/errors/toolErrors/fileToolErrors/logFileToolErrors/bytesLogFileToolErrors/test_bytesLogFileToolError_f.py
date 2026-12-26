"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.bytesLogFileToolErrors.bytesLogFileToolError import *

class Test_bytesLogFileToolError_f(unittest.TestCase):
    """
        functional testing class of the BytesLogFileToolError

            test scenarios:
                1. BytesLogFileToolError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (BytesLogFileToolError, BytesLogFileToolEvent, FileToolError, FileToolEvent, ToolError, ToolEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10601,
            "filePath": "data/report.log",
            "fileAction": "read",
            "targetToolId": 100,
            "targetToolType": "bytesLogFileTool",
            "targetToolName": "bytes log file manager",
            "targetToolVersion": "2.0.1",
            "targetId": 42,
            "targetClassUuid": "target-bytes-file-tool-error-uuid-1234",
            "targetClassName": "SensorTool",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 107001,
            "eventType": "bytesLogFileToolError",
            "event": "Bytes log file tool error on data/report.log",
            "subEvent": "operationFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "BytesLogFileToolError",
            "description": "Bytes log file tool error notification",
            "extraData": {"origin": "nightly job"},
            "classId": 136,
            "classLevel": 2,
            "classCode": 0x546,
            "className": "BytesLogFileToolError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes log file tool error class",
            "tags": ["bytesLogFileTool", "read", "error"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_file_tool_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = BytesLogFileToolError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "bytesLogFileToolError"
            assert err.filePath == "data/report.log"
            assert err.fileAction == "read"

            targetInstance = BytesLogFileTool(id=870, readOnly=False, className="BytesLogFileTool", classId=22, classCode=0x220, toolId=505, toolType="bytesLogFileTool", toolName="bytes log file manager ready", toolVersion="2.0.2")
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 870
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetToolId == 505
            assert err.targetToolType == "bytesLogFileTool"
            assert err.targetToolName == "bytes log file manager ready"
            assert err.targetToolVersion == "2.0.2"

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"filePath": "data/backup.bin", "processed": True}) == True
            assert err.filePath == "data/backup.bin"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"filePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.filePath = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = BytesLogFileToolError(**self.baseData)

        try:
            raise err
        except BytesLogFileToolError as caughtError:
            assert caughtError.id == 10601
            assert caughtError.filePath == "data/report.log"
            assert "filePath: data/report.log" in str(caughtError)

        with self.assertRaises(BytesLogFileToolEvent):
            raise err
        with self.assertRaises(BytesFileToolError):
            raise err
        with self.assertRaises(LogFileToolError):
            raise err
        with self.assertRaises(FileToolError):
            raise err
        with self.assertRaises(BytesFileToolEvent):
            raise err
        with self.assertRaises(LogFileToolEvent):
            raise err
        with self.assertRaises(FileToolEvent):
            raise err
        with self.assertRaises(ToolError):
            raise err
        with self.assertRaises(ToolEvent):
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
        sourceErr = BytesLogFileToolError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = BytesLogFileToolError.__init_from_dict__(exportedDict)
        fromJsonErr = BytesLogFileToolError.__init_from_json__(exportedJson)
        fromBytesErr = BytesLogFileToolError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, BytesLogFileToolError)
            assert isinstance(reconstructed, BytesLogFileToolEvent)
            assert isinstance(reconstructed, BytesFileToolError)
            assert isinstance(reconstructed, LogFileToolError)
            assert isinstance(reconstructed, FileToolError)
            assert isinstance(reconstructed, BytesFileToolEvent)
            assert isinstance(reconstructed, LogFileToolEvent)
            assert isinstance(reconstructed, FileToolEvent)
            assert isinstance(reconstructed, ToolError)
            assert isinstance(reconstructed, ToolEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.filePath == "data/report.log"
            assert reconstructed.eventType == "bytesLogFileToolError"

        targetErr = BytesLogFileToolError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = BytesLogFileToolError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = BytesLogFileToolError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["filePath"] = "forged/path.bin"
        tamperedErr = BytesLogFileToolError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesLogFileToolError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.filePath = "data/moved.bin"
            differences = original.diff(cloneErr)
            assert differences["filePath"] == {"old": "data/report.log", "new": "data/moved.bin"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileToolError(
            filePath="_identity",
            fileAction="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="bytesLogFileToolError_identity",
            event="bytes log file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="BytesLogFileToolError_identity",
            description="instance of bytes log file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="BytesLogFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file tool error_identity",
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
                received = BytesLogFileToolError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesLogFileToolError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesLogFileToolError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
