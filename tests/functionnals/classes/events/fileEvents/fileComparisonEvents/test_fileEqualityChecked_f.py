"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileEqualityChecked import *

class Test_fileEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the FileEqualityChecked

            test scenarios:
                1. FileEqualityChecked lifecycle & automated equality check via check_equality()
                2. Exception raising & hierarchical catching behavior (FileEqualityChecked, FileComparisonEvent, ClassEvent, FileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3301,
            "isEqual": False,
            "comparedId": 43,
            "comparedClassUuid": "compared-eq-uuid-5678",
            "comparedClassName": "SensorFile",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetFilePath": "data/report.txt",
            "targetFileName": "report.txt",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "primary-eq-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 34001,
            "eventType": "fileComparisonEvent",
            "event": "Sensor node equality checked",
            "subEvent": "equalityVerified",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FileEqualityChecked",
            "description": "File equality check notification event",
            "extraData": {"auditMode": "strict"},
            "classId": 57,
            "classLevel": 1,
            "classCode": 0x328,
            "className": "FileEqualityChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "File equality checked event class",
            "tags": ["file", "equality", "comparison"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_file_equality_checked_lifecycle_and_check_equality(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FileEqualityChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.isEqual == False

            instA = File(id=80, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__, priority=1)
            instB = instA.clone(readOnly=False)
            instB._uuid = instA.uuid
            instB._instantiationDatetime = instA.instantiationDatetime
            instB._lastModificationDatetime = instA.lastModificationDatetime

            assert evt.check_equality(instA, instB) == True
            assert evt.targetFilePath == instA.filePath
            assert evt.targetFileName == instA.fileName
            assert evt.targetFileSize == instA.fileSize
            assert evt.targetFileChecksum == instA.fileChecksum
            assert evt.isEqual == True
            assert evt.targetId == 80
            assert evt.comparedId == 80

            instB.priority = 3
            assert evt.check_equality(instA, instB) == True
            assert evt.isEqual == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.check_equality(instA, instB) == False
        with self.assertRaises(PermissionError):
            evt.isEqual = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FileEqualityChecked(**self.baseData)

        try:
            raise evt
        except FileEqualityChecked as caughtEvent:
            assert caughtEvent.id == 3301
            assert caughtEvent.isEqual == False
            assert "isEqual: False" in str(caughtEvent)

        with self.assertRaises(FileComparisonEvent):
            raise evt
        with self.assertRaises(ClassComparisonEvent):
            raise evt
        with self.assertRaises(FileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FileEqualityChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FileEqualityChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = FileEqualityChecked.__init_from_json__(exportedJson)
        fromBytesEvt = FileEqualityChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FileEqualityChecked)
            assert isinstance(reconstructed, FileComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, FileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.isEqual == sourceEvt.isEqual

        targetEvt = FileEqualityChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FileEqualityChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FileEqualityChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isEqual"] = True
        tamperedEvt = FileEqualityChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileEqualityChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isEqual = True
            differences = original.diff(cloneEvt)
            assert differences["isEqual"] == {"old": False, "new": True}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file equality checked event_identity",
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
                received = FileEqualityChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FileEqualityChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FileEqualityChecked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
