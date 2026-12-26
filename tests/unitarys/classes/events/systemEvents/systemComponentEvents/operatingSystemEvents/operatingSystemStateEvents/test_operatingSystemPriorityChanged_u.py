"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemPriorityChanged import *

class Test_operatingSystemPriorityChanged_u(unittest.TestCase):
    """
        testing class of the OperatingSystemPriorityChanged

            attribute:
                operatingSystemPriorityChanged: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemPriorityChanged(self, readOnly: bool = False):
        return OperatingSystemPriorityChanged(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemPriorityChanged",
            event="operating system priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemPriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.operatingSystemPriorityChanged = self.build_operatingSystemPriorityChanged()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemPriorityChanged, OperatingSystemPriorityChanged)
        assert isinstance(self.operatingSystemPriorityChanged, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemPriorityChanged, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemPriorityChanged, OperatingSystemEvent)
        assert isinstance(self.operatingSystemPriorityChanged, SystemComponentPriorityChanged)
        assert isinstance(self.operatingSystemPriorityChanged, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemPriorityChanged, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemPriorityChanged, SystemComponentEvent)
        assert isinstance(self.operatingSystemPriorityChanged, ClassStateEvent)
        assert isinstance(self.operatingSystemPriorityChanged, ClassEvent)
        assert isinstance(self.operatingSystemPriorityChanged, Event)
        assert isinstance(self.operatingSystemPriorityChanged, MainClass)
        assert isinstance(self.operatingSystemPriorityChanged, Exception)

        assert self.operatingSystemPriorityChanged.id == 1
        assert self.operatingSystemPriorityChanged.stateName == "readOnly"
        assert self.operatingSystemPriorityChanged.oldState == "False"
        assert self.operatingSystemPriorityChanged.newState == "True"
        assert self.operatingSystemPriorityChanged.targetOperatingSystemRelease == "11"
        assert self.operatingSystemPriorityChanged.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemPriorityChanged.targetComponentName == "test component"
        assert self.operatingSystemPriorityChanged.targetComponentType == "graphicCard"
        assert self.operatingSystemPriorityChanged.targetSystemId == 7
        assert self.operatingSystemPriorityChanged.targetId == 42
        assert self.operatingSystemPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemPriorityChanged.targetClassName == "TestTarget"
        assert self.operatingSystemPriorityChanged.targetClassId == 10
        assert self.operatingSystemPriorityChanged.targetClassCode == 256
        assert self.operatingSystemPriorityChanged.eventType == "operatingSystemPriorityChanged"
        assert self.operatingSystemPriorityChanged.event == "operating system priority changed"
        assert self.operatingSystemPriorityChanged.classType == "OperatingSystemPriorityChanged"
        assert self.operatingSystemPriorityChanged.className == "OperatingSystemPriorityChanged"
        assert self.operatingSystemPriorityChanged.isConform == True

    def test_creation(self):
        defaultOperatingSystemPriorityChanged = OperatingSystemPriorityChanged()
        assert defaultOperatingSystemPriorityChanged.id == 0
        assert defaultOperatingSystemPriorityChanged.readOnly == True
        assert defaultOperatingSystemPriorityChanged.stateName == "priority"
        assert defaultOperatingSystemPriorityChanged.oldState == "0"
        assert defaultOperatingSystemPriorityChanged.newState == "1"
        assert defaultOperatingSystemPriorityChanged.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemPriorityChanged.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemPriorityChanged.targetComponentName == ""
        assert defaultOperatingSystemPriorityChanged.targetComponentType == ""
        assert defaultOperatingSystemPriorityChanged.targetSystemId == 0
        assert defaultOperatingSystemPriorityChanged.targetId == 0
        assert defaultOperatingSystemPriorityChanged.targetClassUuid == ""
        assert defaultOperatingSystemPriorityChanged.targetClassName == ""
        assert defaultOperatingSystemPriorityChanged.targetClassId == 0
        assert defaultOperatingSystemPriorityChanged.targetClassCode == 0
        assert defaultOperatingSystemPriorityChanged.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemPriorityChanged.event == "operating system priority changed"
        assert defaultOperatingSystemPriorityChanged.eventCode == 0
        assert defaultOperatingSystemPriorityChanged.eventLevel == 0
        assert defaultOperatingSystemPriorityChanged.classType == "OperatingSystemPriorityChanged"
        assert defaultOperatingSystemPriorityChanged.className == "OperatingSystemPriorityChanged"
        assert defaultOperatingSystemPriorityChanged.isConform == True

        with self.assertRaises(OperatingSystemPriorityChanged):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemPriorityChanged
        with self.assertRaises(Event):
            raise defaultOperatingSystemPriorityChanged

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                OperatingSystemPriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemPriorityChanged.to_dict()
        createdOperatingSystemPriorityChanged = OperatingSystemPriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemPriorityChanged, OperatingSystemPriorityChanged)
        assert createdOperatingSystemPriorityChanged == self.operatingSystemPriorityChanged
        assert createdOperatingSystemPriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemPriorityChanged = OperatingSystemPriorityChanged.__init_from_json__(self.operatingSystemPriorityChanged.to_json())
        assert isinstance(createdOperatingSystemPriorityChanged, OperatingSystemPriorityChanged)
        assert createdOperatingSystemPriorityChanged == self.operatingSystemPriorityChanged

        with self.assertRaises(TypeError):
            OperatingSystemPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemPriorityChanged = OperatingSystemPriorityChanged.__init_from_bytes__(self.operatingSystemPriorityChanged.to_bytes())
        assert isinstance(createdOperatingSystemPriorityChanged, OperatingSystemPriorityChanged)
        assert createdOperatingSystemPriorityChanged == self.operatingSystemPriorityChanged

        with self.assertRaises(TypeError):
            OperatingSystemPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemPriorityChanged, attributeName, newValue)
            assert getattr(self.operatingSystemPriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemPriorityChanged, attributeName, badValue)
            assert getattr(self.operatingSystemPriorityChanged, attributeName) == newValue

            self.operatingSystemPriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemPriorityChanged, attributeName, newValue)
            self.operatingSystemPriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemPriorityChanged.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemPriorityChanged, attributeName)
            setattr(self.operatingSystemPriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemPriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemPriorityChanged.check_attributes_conformity() == False
            assert self.operatingSystemPriorityChanged.isConform == False
            assert str(self.operatingSystemPriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemPriorityChanged, f"_{attributeName}", value)
            assert getattr(self.operatingSystemPriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemPriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemPriorityChanged.set_target_from_instance(source) == True
        assert self.operatingSystemPriorityChanged.targetId == 55
        assert self.operatingSystemPriorityChanged.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityChanged.targetClassName == source.className
        assert self.operatingSystemPriorityChanged.targetClassId == 12
        assert self.operatingSystemPriorityChanged.targetClassCode == 0x120
        assert self.operatingSystemPriorityChanged.targetComponentName == source.componentName
        assert self.operatingSystemPriorityChanged.targetComponentType == source.componentType
        assert self.operatingSystemPriorityChanged.targetSystemId == source.systemId
        assert self.operatingSystemPriorityChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemPriorityChanged.set_target_from_instance(badSource) == False
        assert self.operatingSystemPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.operatingSystemPriorityChanged.set_target_from_instance(source) == False

        self.operatingSystemPriorityChanged.lock()
        assert self.operatingSystemPriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemPriorityChanged.set_target_from_component(source) == True
        assert self.operatingSystemPriorityChanged.targetId == 55
        assert self.operatingSystemPriorityChanged.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityChanged.targetClassName == source.className
        assert self.operatingSystemPriorityChanged.targetClassId == 12
        assert self.operatingSystemPriorityChanged.targetClassCode == 0x120
        assert self.operatingSystemPriorityChanged.targetComponentName == source.componentName
        assert self.operatingSystemPriorityChanged.targetComponentType == source.componentType
        assert self.operatingSystemPriorityChanged.targetSystemId == source.systemId
        assert self.operatingSystemPriorityChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemPriorityChanged.set_target_from_component(badSource) == False
        assert self.operatingSystemPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.operatingSystemPriorityChanged.set_target_from_component(source) == False

        self.operatingSystemPriorityChanged.lock()
        assert self.operatingSystemPriorityChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemPriorityChanged.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.operatingSystemPriorityChanged.stateName == "isActive"
        assert self.operatingSystemPriorityChanged.oldState == "old"
        assert self.operatingSystemPriorityChanged.newState == "new"
        assert self.operatingSystemPriorityChanged.targetOperatingSystemRelease == "12"
        assert self.operatingSystemPriorityChanged.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemPriorityChanged.targetComponentName == "new component"
        assert self.operatingSystemPriorityChanged.targetComponentType == "soundCard"
        assert self.operatingSystemPriorityChanged.targetSystemId == 8
        assert self.operatingSystemPriorityChanged.targetId == 43
        assert self.operatingSystemPriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemPriorityChanged.targetClassName == "NewTarget"
        assert self.operatingSystemPriorityChanged.targetClassId == 11
        assert self.operatingSystemPriorityChanged.targetClassCode == 257
        assert self.operatingSystemPriorityChanged.description == "updated"

        assert self.operatingSystemPriorityChanged.update({"unknownKey": 1}) == False
        assert self.operatingSystemPriorityChanged.update("not_a_dict") == False
        assert self.operatingSystemPriorityChanged.update({"readOnly": True}) == True
        assert self.operatingSystemPriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemPriorityChanged.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemPriorityChanged.checksum
        assert "checksum" not in self.operatingSystemPriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemPriorityChanged(readOnly=False)
        assert target.from_dict(self.operatingSystemPriorityChanged.to_dict()) == True
        assert target == self.operatingSystemPriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemPriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemPriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemPriorityChanged)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.operatingSystemPriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemPriorityChanged.uuid == "restored-uuid"
        assert self.operatingSystemPriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemPriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemPriorityChanged.checksum
        assert self.operatingSystemPriorityChanged.restore_identity({}) == False
        assert self.operatingSystemPriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemPriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemPriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemPriorityChanged.clone()
            assert clone.uuid != self.operatingSystemPriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemPriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemPriorityChanged = self.build_operatingSystemPriorityChanged(readOnly=True)
        assert lockedOperatingSystemPriorityChanged.unlock() == True
        assert lockedOperatingSystemPriorityChanged.instanceVersion == 2
        assert lockedOperatingSystemPriorityChanged.unlock() == False
        assert lockedOperatingSystemPriorityChanged.instanceVersion == 2
