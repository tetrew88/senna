"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *

class Test_classModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the ClassModificationDenied

            test scenarios:
                1. ClassModificationDenied lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassModificationDenied, ClassStateEvent, ClassEvent, Event, Exception)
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
            "targetId": 42,
            "targetClassUuid": "denied-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 48001,
            "eventType": "classStateEvent",
            "event": "Write rejected on locked SensorNode",
            "subEvent": "writeBlocked",
            "eventCode": 403,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassModificationDenied",
            "description": "Class modification denied notification event",
            "extraData": {"attemptedField": "priority"},
            "classId": 71,
            "classLevel": 1,
            "classCode": 0x342,
            "className": "ClassModificationDenied",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class modification denied event class",
            "tags": ["class", "denied", "readonly", "state"],
            "sourceName": "security_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_modification_denied_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassModificationDenied(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "readOnly"
            assert evt.oldState == "True"
            assert evt.newState == "True"

            targetInstance = MainClass(id=350, readOnly=True, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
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
        evt = ClassModificationDenied(**self.baseData)

        try:
            raise evt
        except ClassModificationDenied as caughtEvent:
            assert caughtEvent.id == 4701
            assert caughtEvent.stateName == "readOnly"
            assert "stateName: readOnly" in str(caughtEvent)

        with self.assertRaises(ClassStateEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassModificationDenied(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassModificationDenied.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassModificationDenied.__init_from_json__(exportedJson)
        fromBytesEvt = ClassModificationDenied.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassModificationDenied)
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "readOnly"
            assert reconstructed.oldState == "True"
            assert reconstructed.newState == "True"

        targetEvt = ClassModificationDenied(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassModificationDenied(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassModificationDenied(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = ClassModificationDenied(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassModificationDenied(**self.baseData)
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