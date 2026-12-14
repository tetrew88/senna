"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *

class Test_classTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the ClassTimeToLiveResetted

            test scenarios:
                1. ClassTimeToLiveResetted lifecycle & TTL sync via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassTimeToLiveResetted, ClassTimeToLiveUpdated, ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4601,
            "oldTimeToLive": 300,
            "newTimeToLive": 300,
            "targetId": 42,
            "targetClassUuid": "ttl-resetted-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 47001,
            "eventType": "classLifeCycleEvent",
            "event": "Sensor node timeToLive resetted",
            "subEvent": "heartbeatReceived",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTimeToLiveResetted",
            "description": "Class TTL reset notification event",
            "extraData": {"trigger": "heartbeat"},
            "classId": 70,
            "classLevel": 1,
            "classCode": 0x341,
            "className": "ClassTimeToLiveResetted",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class time to live resetted event class",
            "tags": ["class", "ttl", "resetted", "lifecycle"],
            "sourceName": "ttl_watchdog",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_ttl_resetted_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTimeToLiveResetted(**self.baseData)
            assert evt.isConform == True
            assert evt.oldTimeToLive == 300
            assert evt.newTimeToLive == 300

            targetInstance = MainClass(id=340, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220, timeToLive=600)
            assert targetInstance.reset_timeToLive() == True
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 340
            assert evt.targetClassUuid == targetInstance.uuid
            assert evt.oldTimeToLive == 600
            assert evt.newTimeToLive == 600

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"newTimeToLive": 900, "processed": True}) == True
            assert evt.newTimeToLive == 900
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newTimeToLive": 0}) == False
        with self.assertRaises(PermissionError):
            evt.newTimeToLive = 0

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTimeToLiveResetted(**self.baseData)

        try:
            raise evt
        except ClassTimeToLiveResetted as caughtEvent:
            assert caughtEvent.id == 4601
            assert caughtEvent.newTimeToLive == 300
            assert "newTimeToLive: 300" in str(caughtEvent)

        with self.assertRaises(ClassTimeToLiveUpdated):
            raise evt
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
        sourceEvt = ClassTimeToLiveResetted(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTimeToLiveResetted.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTimeToLiveResetted.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTimeToLiveResetted.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTimeToLiveResetted)
            assert isinstance(reconstructed, ClassTimeToLiveUpdated)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.oldTimeToLive == sourceEvt.oldTimeToLive
            assert reconstructed.newTimeToLive == sourceEvt.newTimeToLive

        targetEvt = ClassTimeToLiveResetted(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTimeToLiveResetted(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTimeToLiveResetted(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newTimeToLive"] = 0
        tamperedEvt = ClassTimeToLiveResetted(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTimeToLiveResetted(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newTimeToLive = 1800
            differences = original.diff(cloneEvt)
            assert differences["newTimeToLive"] == {"old": 300, "new": 1800}