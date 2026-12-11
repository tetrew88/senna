"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *

class Test_classCloned_f(unittest.TestCase):
    """
        functional testing class of the ClassCloned

            test scenarios:
                1. ClassCloned lifecycle & dual binding (set_target_from_instance + set_clone_from_instance)
                2. Exception raising & hierarchical catching behavior (ClassCloned, ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1301,
            "cloneId": 100,
            "cloneUuid": "clone-instance-uuid-5678",
            "targetId": 42,
            "targetClassUuid": "cloned-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 14001,
            "eventType": "classLifeCycleEvent",
            "event": "Sensor node instance cloned",
            "subEvent": "nodeDuplicated",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassCloned",
            "description": "Class cloning notification event",
            "extraData": {"deepCopy": True},
            "classId": 37,
            "classLevel": 1,
            "classCode": 0x308,
            "className": "ClassCloned",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class cloned event class",
            "tags": ["class", "cloned", "lifecycle"],
            "sourceName": "clone_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_cloned_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassCloned(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1301
            assert evt.targetId == 42
            assert evt.cloneId == 100

            originalInstance = MainClass(id=50, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            clonedInstance = originalInstance.clone(readOnly=False)
            clonedInstance.id = 51

            assert evt.set_target_from_instance(originalInstance) == True
            assert evt.set_clone_from_instance(clonedInstance) == True
            assert evt.targetId == 50
            assert evt.targetClassUuid == originalInstance.uuid
            assert evt.cloneId == 51
            assert evt.cloneUuid == clonedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"cloneId": 52, "processed": True}) == True
            assert evt.cloneId == 52
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(originalInstance) == False
        assert evt.set_clone_from_instance(clonedInstance) == False
        assert evt.update({"cloneId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.cloneId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassCloned(**self.baseData)

        try:
            raise evt
        except ClassCloned as caughtEvent:
            assert caughtEvent.id == 1301
            assert caughtEvent.cloneId == 100
            assert caughtEvent.targetId == 42
            assert "cloneId: 100" in str(caughtEvent)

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
        sourceEvt = ClassCloned(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassCloned.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassCloned.__init_from_json__(exportedJson)
        fromBytesEvt = ClassCloned.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassCloned)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.cloneId == sourceEvt.cloneId
            assert reconstructed.cloneUuid == sourceEvt.cloneUuid
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassCloned(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassCloned(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassCloned(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["cloneId"] = 999
        tamperedEvt = ClassCloned(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassCloned(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.cloneId = 200
            cloneEvt.cloneUuid = "modified-clone-uuid"
            differences = original.diff(cloneEvt)
            assert differences["cloneId"] == {"old": 100, "new": 200}
            assert differences["cloneUuid"] == {"old": "clone-instance-uuid-5678", "new": "modified-clone-uuid"}