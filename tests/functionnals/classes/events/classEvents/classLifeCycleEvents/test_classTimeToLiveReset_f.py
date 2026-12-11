"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveReset import *

class Test_classTimeToLiveReset_f(unittest.TestCase):
    """
        functional testing class of the ClassTimeToLiveReset

            test scenarios:
                1. ClassTimeToLiveReset lifecycle & target binding via set_target_from_instance() after reset_timeToLive()
                2. Exception raising & hierarchical catching behavior (ClassTimeToLiveReset, ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2401,
            "targetTimeToLive": 300,
            "targetId": 42,
            "targetClassUuid": "ttl-reset-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 25001,
            "eventType": "classTimeToLiveReset",
            "event": "Sensor node time to live reset",
            "subEvent": "heartbeatRenewed",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassTimeToLiveReset",
            "description": "Class TTL reset notification event",
            "extraData": {"reason": "keep_alive_ping"},
            "classId": 48,
            "classLevel": 1,
            "classCode": 0x319,
            "className": "ClassTimeToLiveReset",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class time to live reset event class",
            "tags": ["class", "ttl", "reset", "lifecycle"],
            "sourceName": "ttl_watchdog",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_ttl_reset_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassTimeToLiveReset(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 2401
            assert evt.targetTimeToLive == 300
            assert evt.targetId == 42

            # Simulation d'un reset_timeToLive() sur une instance MainClass réelle
            sensorInstance = MainClass(id=175, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220, timeToLive=600)
            assert sensorInstance.reset_timeToLive() == True
            assert evt.set_target_from_instance(sensorInstance) == True
            assert evt.targetId == 175
            assert evt.targetClassUuid == sensorInstance.uuid
            assert evt.targetTimeToLive == 600

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetTimeToLive": 900, "processed": True}) == True
            assert evt.targetTimeToLive == 900
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(sensorInstance) == False
        assert evt.update({"targetTimeToLive": 100}) == False
        with self.assertRaises(PermissionError):
            evt.targetTimeToLive = 100

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassTimeToLiveReset(**self.baseData)

        try:
            raise evt
        except ClassTimeToLiveReset as caughtEvent:
            assert caughtEvent.id == 2401
            assert caughtEvent.targetTimeToLive == 300
            assert "targetTimeToLive: 300" in str(caughtEvent)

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
        sourceEvt = ClassTimeToLiveReset(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassTimeToLiveReset.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassTimeToLiveReset.__init_from_json__(exportedJson)
        fromBytesEvt = ClassTimeToLiveReset.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassTimeToLiveReset)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.targetTimeToLive == sourceEvt.targetTimeToLive
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassTimeToLiveReset(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassTimeToLiveReset(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassTimeToLiveReset(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetTimeToLive"] = 9999
        tamperedEvt = ClassTimeToLiveReset(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassTimeToLiveReset(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetTimeToLive = 1200
            differences = original.diff(cloneEvt)
            assert differences["targetTimeToLive"] == {"old": 300, "new": 1200}