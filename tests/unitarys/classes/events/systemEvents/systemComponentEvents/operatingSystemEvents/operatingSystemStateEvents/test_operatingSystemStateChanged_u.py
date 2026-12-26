"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateChanged import *

class Test_operatingSystemStateChanged_u(unittest.TestCase):
    """
        testing class of the OperatingSystemStateChanged

            attribute:
                operatingSystemStateChanged: class to test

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

    def build_operatingSystemStateChanged(self, readOnly: bool = False):
        return OperatingSystemStateChanged(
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
            eventType="operatingSystemStateChanged",
            event="operating system state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStateChanged",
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
            self.operatingSystemStateChanged = self.build_operatingSystemStateChanged()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemStateChanged, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemStateChanged, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemStateChanged, OperatingSystemEvent)
        assert isinstance(self.operatingSystemStateChanged, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemStateChanged, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemStateChanged, SystemComponentEvent)
        assert isinstance(self.operatingSystemStateChanged, ClassStateEvent)
        assert isinstance(self.operatingSystemStateChanged, ClassEvent)
        assert isinstance(self.operatingSystemStateChanged, Event)
        assert isinstance(self.operatingSystemStateChanged, MainClass)
        assert isinstance(self.operatingSystemStateChanged, Exception)

        assert self.operatingSystemStateChanged.id == 1
        assert self.operatingSystemStateChanged.stateName == "readOnly"
        assert self.operatingSystemStateChanged.oldState == "False"
        assert self.operatingSystemStateChanged.newState == "True"
        assert self.operatingSystemStateChanged.targetOperatingSystemRelease == "11"
        assert self.operatingSystemStateChanged.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemStateChanged.targetComponentName == "test component"
        assert self.operatingSystemStateChanged.targetComponentType == "graphicCard"
        assert self.operatingSystemStateChanged.targetSystemId == 7
        assert self.operatingSystemStateChanged.targetId == 42
        assert self.operatingSystemStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemStateChanged.targetClassName == "TestTarget"
        assert self.operatingSystemStateChanged.targetClassId == 10
        assert self.operatingSystemStateChanged.targetClassCode == 256
        assert self.operatingSystemStateChanged.eventType == "operatingSystemStateChanged"
        assert self.operatingSystemStateChanged.event == "operating system state changed"
        assert self.operatingSystemStateChanged.classType == "OperatingSystemStateChanged"
        assert self.operatingSystemStateChanged.className == "OperatingSystemStateChanged"
        assert self.operatingSystemStateChanged.isConform == True

    def test_creation(self):
        defaultOperatingSystemStateChanged = OperatingSystemStateChanged()
        assert defaultOperatingSystemStateChanged.id == 0
        assert defaultOperatingSystemStateChanged.readOnly == True
        assert defaultOperatingSystemStateChanged.stateName == ""
        assert defaultOperatingSystemStateChanged.oldState == ""
        assert defaultOperatingSystemStateChanged.newState == ""
        assert defaultOperatingSystemStateChanged.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemStateChanged.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemStateChanged.targetComponentName == ""
        assert defaultOperatingSystemStateChanged.targetComponentType == ""
        assert defaultOperatingSystemStateChanged.targetSystemId == 0
        assert defaultOperatingSystemStateChanged.targetId == 0
        assert defaultOperatingSystemStateChanged.targetClassUuid == ""
        assert defaultOperatingSystemStateChanged.targetClassName == ""
        assert defaultOperatingSystemStateChanged.targetClassId == 0
        assert defaultOperatingSystemStateChanged.targetClassCode == 0
        assert defaultOperatingSystemStateChanged.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemStateChanged.event == "operating system state changed"
        assert defaultOperatingSystemStateChanged.eventCode == 0
        assert defaultOperatingSystemStateChanged.eventLevel == 0
        assert defaultOperatingSystemStateChanged.classType == "OperatingSystemStateChanged"
        assert defaultOperatingSystemStateChanged.className == "OperatingSystemStateChanged"
        assert defaultOperatingSystemStateChanged.isConform == True

        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemStateChanged
        with self.assertRaises(Event):
            raise defaultOperatingSystemStateChanged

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
                OperatingSystemStateChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemStateChanged.to_dict()
        createdOperatingSystemStateChanged = OperatingSystemStateChanged.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemStateChanged, OperatingSystemStateChanged)
        assert createdOperatingSystemStateChanged == self.operatingSystemStateChanged
        assert createdOperatingSystemStateChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemStateChanged = OperatingSystemStateChanged.__init_from_json__(self.operatingSystemStateChanged.to_json())
        assert isinstance(createdOperatingSystemStateChanged, OperatingSystemStateChanged)
        assert createdOperatingSystemStateChanged == self.operatingSystemStateChanged

        with self.assertRaises(TypeError):
            OperatingSystemStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemStateChanged = OperatingSystemStateChanged.__init_from_bytes__(self.operatingSystemStateChanged.to_bytes())
        assert isinstance(createdOperatingSystemStateChanged, OperatingSystemStateChanged)
        assert createdOperatingSystemStateChanged == self.operatingSystemStateChanged

        with self.assertRaises(TypeError):
            OperatingSystemStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemStateChanged, attributeName, newValue)
            assert getattr(self.operatingSystemStateChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemStateChanged, attributeName, badValue)
            assert getattr(self.operatingSystemStateChanged, attributeName) == newValue

            self.operatingSystemStateChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemStateChanged, attributeName, newValue)
            self.operatingSystemStateChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemStateChanged.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemStateChanged, attributeName)
            setattr(self.operatingSystemStateChanged, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemStateChanged, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemStateChanged.check_attributes_conformity() == False
            assert self.operatingSystemStateChanged.isConform == False
            assert str(self.operatingSystemStateChanged) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemStateChanged, f"_{attributeName}", value)
            assert getattr(self.operatingSystemStateChanged, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemStateChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemStateChanged.set_target_from_instance(source) == True
        assert self.operatingSystemStateChanged.targetId == 55
        assert self.operatingSystemStateChanged.targetClassUuid == source.uuid
        assert self.operatingSystemStateChanged.targetClassName == source.className
        assert self.operatingSystemStateChanged.targetClassId == 12
        assert self.operatingSystemStateChanged.targetClassCode == 0x120
        assert self.operatingSystemStateChanged.targetComponentName == source.componentName
        assert self.operatingSystemStateChanged.targetComponentType == source.componentType
        assert self.operatingSystemStateChanged.targetSystemId == source.systemId
        assert self.operatingSystemStateChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateChanged.set_target_from_instance(badSource) == False
        assert self.operatingSystemStateChanged.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateChanged.set_target_from_instance(source) == False

        self.operatingSystemStateChanged.lock()
        assert self.operatingSystemStateChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemStateChanged.set_target_from_component(source) == True
        assert self.operatingSystemStateChanged.targetId == 55
        assert self.operatingSystemStateChanged.targetClassUuid == source.uuid
        assert self.operatingSystemStateChanged.targetClassName == source.className
        assert self.operatingSystemStateChanged.targetClassId == 12
        assert self.operatingSystemStateChanged.targetClassCode == 0x120
        assert self.operatingSystemStateChanged.targetComponentName == source.componentName
        assert self.operatingSystemStateChanged.targetComponentType == source.componentType
        assert self.operatingSystemStateChanged.targetSystemId == source.systemId
        assert self.operatingSystemStateChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateChanged.set_target_from_component(badSource) == False
        assert self.operatingSystemStateChanged.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateChanged.set_target_from_component(source) == False

        self.operatingSystemStateChanged.lock()
        assert self.operatingSystemStateChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemStateChanged.update({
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
        assert self.operatingSystemStateChanged.stateName == "isActive"
        assert self.operatingSystemStateChanged.oldState == "old"
        assert self.operatingSystemStateChanged.newState == "new"
        assert self.operatingSystemStateChanged.targetOperatingSystemRelease == "12"
        assert self.operatingSystemStateChanged.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemStateChanged.targetComponentName == "new component"
        assert self.operatingSystemStateChanged.targetComponentType == "soundCard"
        assert self.operatingSystemStateChanged.targetSystemId == 8
        assert self.operatingSystemStateChanged.targetId == 43
        assert self.operatingSystemStateChanged.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemStateChanged.targetClassName == "NewTarget"
        assert self.operatingSystemStateChanged.targetClassId == 11
        assert self.operatingSystemStateChanged.targetClassCode == 257
        assert self.operatingSystemStateChanged.description == "updated"

        assert self.operatingSystemStateChanged.update({"unknownKey": 1}) == False
        assert self.operatingSystemStateChanged.update("not_a_dict") == False
        assert self.operatingSystemStateChanged.update({"readOnly": True}) == True
        assert self.operatingSystemStateChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemStateChanged.to_dict()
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
        assert data["checksum"] == self.operatingSystemStateChanged.checksum
        assert "checksum" not in self.operatingSystemStateChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemStateChanged(readOnly=False)
        assert target.from_dict(self.operatingSystemStateChanged.to_dict()) == True
        assert target == self.operatingSystemStateChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemStateChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemStateChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemStateChanged)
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
        assert self.operatingSystemStateChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemStateChanged.uuid == "restored-uuid"
        assert self.operatingSystemStateChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemStateChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemStateChanged.checksum
        assert self.operatingSystemStateChanged.restore_identity({}) == False
        assert self.operatingSystemStateChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemStateChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemStateChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemStateChanged.clone()
            assert clone.uuid != self.operatingSystemStateChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemStateChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemStateChanged = self.build_operatingSystemStateChanged(readOnly=True)
        assert lockedOperatingSystemStateChanged.unlock() == True
        assert lockedOperatingSystemStateChanged.instanceVersion == 2
        assert lockedOperatingSystemStateChanged.unlock() == False
        assert lockedOperatingSystemStateChanged.instanceVersion == 2
