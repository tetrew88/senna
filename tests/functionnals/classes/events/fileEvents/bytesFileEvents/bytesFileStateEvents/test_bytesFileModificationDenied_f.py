"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileModificationDenied import *

class Test_bytesFileModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the BytesFileModificationDenied

            test scenarios:
                1. BytesFileModificationDenied lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (BytesFileModificationDenied, FileStateEvent, ClassEvent, BytesFileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4701,
            "stateName": "readOnly",
            "oldState": "True",
            "newState": "True",
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/report.bin",
            "targetFileName": "report.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "denied-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 48001,
            "eventType": "bytesFileStateEvent",
            "event": "Write rejected on locked SensorNode",
            "subEvent": "writeBlocked",
            "eventCode": 403,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "BytesFileModificationDenied",
            "description": "Bytes file modification denied notification event",
            "extraData": {"attemptedField": "priority"},
            "classId": 71,
            "classLevel": 1,
            "classCode": 0x342,
            "className": "BytesFileModificationDenied",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes file modification denied event class",
            "tags": ["file", "bytes", "denied", "readonly", "state"],
            "sourceName": "security_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_bytes_file_modification_denied_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = BytesFileModificationDenied(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "readOnly"
            assert evt.oldState == "True"
            assert evt.newState == "True"

            targetInstance = BytesFile(id=350, readOnly=True, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 350
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "auditLogged", "processed": True}) == True
            assert evt.subEvent == "auditLogged"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.subEvent = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = BytesFileModificationDenied(**self.baseData)

        try:
            raise evt
        except BytesFileModificationDenied as caughtEvent:
            assert caughtEvent.id == 4701
            assert caughtEvent.stateName == "readOnly"
            assert "stateName: readOnly" in str(caughtEvent)

        with self.assertRaises(FileStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
            raise evt
        with self.assertRaises(BytesFileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = BytesFileModificationDenied(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = BytesFileModificationDenied.__init_from_dict__(exportedDict)
        fromJsonEvt = BytesFileModificationDenied.__init_from_json__(exportedJson)
        fromBytesEvt = BytesFileModificationDenied.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, BytesFileModificationDenied)
            assert isinstance(reconstructed, FileStateEvent)
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, BytesFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "readOnly"
            assert reconstructed.oldState == "True"
            assert reconstructed.newState == "True"

        targetEvt = BytesFileModificationDenied(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = BytesFileModificationDenied(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = BytesFileModificationDenied(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = BytesFileModificationDenied(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesFileModificationDenied(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.subEvent = "escalatedAlert"
            differences = original.diff(cloneEvt)
            assert differences["subEvent"] == {"old": "writeBlocked", "new": "escalatedAlert"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="True_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileStateEvent_identity",
            event="bytes file modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileModificationDenied_identity",
            description="instance of bytes file modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file modification denied event_identity",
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
                received = BytesFileModificationDenied.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesFileModificationDenied.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesFileModificationDenied(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_bytes_mothers(self):
        for mother in (FileModificationDenied, BytesFileStateEvent,):
            with self.assertRaises(mother):
                raise BytesFileModificationDenied()


    """bytes scenarios"""
    def test_scenario_real_bytes_png_then_text_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données été.bin")
            targetFile = BytesFile(filePath=filePath, readOnly=False)
            instance = BytesFileModificationDenied(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                ("été".encode(BYTES_ENCODING), True, "", False),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesFileModificationDenied.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary
