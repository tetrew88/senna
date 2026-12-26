"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveUpdated import *

class Test_classTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the ClassTimeToLiveUpdated

            test scenarios:
                1. ClassTimeToLiveUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTimeToLiveUpdated, ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4501,
            "oldTimeToLive": 60,
            "newTimeToLive": 600,
            "targetId": 42,
            "targetClassUuid": "ttl-updated-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 46001,
            "eventType": "classLifeCycleEvent",
            "event": "Sensor node timeToLive updated",
            "subEvent": "ttlExtended",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTimeToLiveUpdated",
            "description": "Class TTL modification notification event",
            "extraData": {"policy": "extended_retention"},
            "classId": 69,
            "classLevel": 1,
            "classCode": 0x340,
            "className": "ClassTimeToLiveUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class time to live updated event class",
            "tags": ["class", "ttl", "updated", "lifecycle"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_ttl_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTimeToLiveUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.oldTimeToLive == 60
            assert evt.newTimeToLive == 600

            targetInstance = MainClass(id=330, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220, timeToLive=120)
            oldTtl = targetInstance.timeToLive
            targetInstance.timeToLive = 900
            newTtl = targetInstance.timeToLive

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.update({"oldTimeToLive": oldTtl, "newTimeToLive": newTtl}) == True
            assert evt.targetId == 330
            assert evt.oldTimeToLive == 120
            assert evt.newTimeToLive == 900

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newTimeToLive": 0}) == False
        with self.assertRaises(PermissionError):
            evt.newTimeToLive = 0

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTimeToLiveUpdated(**self.baseData)

        try:
            raise evt
        except ClassTimeToLiveUpdated as caughtEvent:
            assert caughtEvent.id == 4501
            assert caughtEvent.newTimeToLive == 600
            assert "newTimeToLive: 600" in str(caughtEvent)

        with self.assertRaises(ClassLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassTimeToLiveUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTimeToLiveUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTimeToLiveUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTimeToLiveUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTimeToLiveUpdated)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.oldTimeToLive == sourceEvt.oldTimeToLive
            assert reconstructed.newTimeToLive == sourceEvt.newTimeToLive

        targetEvt = ClassTimeToLiveUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTimeToLiveUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTimeToLiveUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newTimeToLive"] = 0
        tamperedEvt = ClassTimeToLiveUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTimeToLiveUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newTimeToLive = 1200
            differences = original.diff(cloneEvt)
            assert differences["newTimeToLive"] == {"old": 600, "new": 1200}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTimeToLiveUpdated_identity",
            description="instance of class time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class time to live updated event_identity",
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
                received = ClassTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ClassTimeToLiveUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ClassTimeToLiveUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
