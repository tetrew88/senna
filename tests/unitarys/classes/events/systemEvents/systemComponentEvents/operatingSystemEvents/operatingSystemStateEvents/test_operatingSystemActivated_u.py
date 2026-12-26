"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemActivated import *

class Test_operatingSystemActivated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemActivated

            attribute:
                operatingSystemActivated: class to test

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

    def build_operatingSystemActivated(self, readOnly: bool = False):
        return OperatingSystemActivated(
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
            eventType="operatingSystemActivated",
            event="operating system activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemActivated",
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
            self.operatingSystemActivated = self.build_operatingSystemActivated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemActivated, OperatingSystemActivated)
        assert isinstance(self.operatingSystemActivated, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemActivated, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemActivated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemActivated, SystemComponentActivated)
        assert isinstance(self.operatingSystemActivated, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemActivated, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemActivated, SystemComponentEvent)
        assert isinstance(self.operatingSystemActivated, ClassStateEvent)
        assert isinstance(self.operatingSystemActivated, ClassEvent)
        assert isinstance(self.operatingSystemActivated, Event)
        assert isinstance(self.operatingSystemActivated, MainClass)
        assert isinstance(self.operatingSystemActivated, Exception)

        assert self.operatingSystemActivated.id == 1
        assert self.operatingSystemActivated.stateName == "readOnly"
        assert self.operatingSystemActivated.oldState == "False"
        assert self.operatingSystemActivated.newState == "True"
        assert self.operatingSystemActivated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemActivated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemActivated.targetComponentName == "test component"
        assert self.operatingSystemActivated.targetComponentType == "graphicCard"
        assert self.operatingSystemActivated.targetSystemId == 7
        assert self.operatingSystemActivated.targetId == 42
        assert self.operatingSystemActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemActivated.targetClassName == "TestTarget"
        assert self.operatingSystemActivated.targetClassId == 10
        assert self.operatingSystemActivated.targetClassCode == 256
        assert self.operatingSystemActivated.eventType == "operatingSystemActivated"
        assert self.operatingSystemActivated.event == "operating system activated"
        assert self.operatingSystemActivated.classType == "OperatingSystemActivated"
        assert self.operatingSystemActivated.className == "OperatingSystemActivated"
        assert self.operatingSystemActivated.isConform == True

    def test_creation(self):
        defaultOperatingSystemActivated = OperatingSystemActivated()
        assert defaultOperatingSystemActivated.id == 0
        assert defaultOperatingSystemActivated.readOnly == True
        assert defaultOperatingSystemActivated.stateName == "isActive"
        assert defaultOperatingSystemActivated.oldState == "False"
        assert defaultOperatingSystemActivated.newState == "True"
        assert defaultOperatingSystemActivated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemActivated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemActivated.targetComponentName == ""
        assert defaultOperatingSystemActivated.targetComponentType == ""
        assert defaultOperatingSystemActivated.targetSystemId == 0
        assert defaultOperatingSystemActivated.targetId == 0
        assert defaultOperatingSystemActivated.targetClassUuid == ""
        assert defaultOperatingSystemActivated.targetClassName == ""
        assert defaultOperatingSystemActivated.targetClassId == 0
        assert defaultOperatingSystemActivated.targetClassCode == 0
        assert defaultOperatingSystemActivated.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemActivated.event == "operating system activated"
        assert defaultOperatingSystemActivated.eventCode == 0
        assert defaultOperatingSystemActivated.eventLevel == 0
        assert defaultOperatingSystemActivated.classType == "OperatingSystemActivated"
        assert defaultOperatingSystemActivated.className == "OperatingSystemActivated"
        assert defaultOperatingSystemActivated.isConform == True

        with self.assertRaises(OperatingSystemActivated):
            raise defaultOperatingSystemActivated
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemActivated
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(SystemComponentActivated):
            raise defaultOperatingSystemActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemActivated
        with self.assertRaises(Event):
            raise defaultOperatingSystemActivated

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
                OperatingSystemActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemActivated.to_dict()
        createdOperatingSystemActivated = OperatingSystemActivated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemActivated, OperatingSystemActivated)
        assert createdOperatingSystemActivated == self.operatingSystemActivated
        assert createdOperatingSystemActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemActivated = OperatingSystemActivated.__init_from_json__(self.operatingSystemActivated.to_json())
        assert isinstance(createdOperatingSystemActivated, OperatingSystemActivated)
        assert createdOperatingSystemActivated == self.operatingSystemActivated

        with self.assertRaises(TypeError):
            OperatingSystemActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemActivated = OperatingSystemActivated.__init_from_bytes__(self.operatingSystemActivated.to_bytes())
        assert isinstance(createdOperatingSystemActivated, OperatingSystemActivated)
        assert createdOperatingSystemActivated == self.operatingSystemActivated

        with self.assertRaises(TypeError):
            OperatingSystemActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemActivated, attributeName, newValue)
            assert getattr(self.operatingSystemActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemActivated, attributeName, badValue)
            assert getattr(self.operatingSystemActivated, attributeName) == newValue

            self.operatingSystemActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemActivated, attributeName, newValue)
            self.operatingSystemActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemActivated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemActivated, attributeName)
            setattr(self.operatingSystemActivated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemActivated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemActivated.check_attributes_conformity() == False
            assert self.operatingSystemActivated.isConform == False
            assert str(self.operatingSystemActivated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemActivated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemActivated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemActivated.set_target_from_instance(source) == True
        assert self.operatingSystemActivated.targetId == 55
        assert self.operatingSystemActivated.targetClassUuid == source.uuid
        assert self.operatingSystemActivated.targetClassName == source.className
        assert self.operatingSystemActivated.targetClassId == 12
        assert self.operatingSystemActivated.targetClassCode == 0x120
        assert self.operatingSystemActivated.targetComponentName == source.componentName
        assert self.operatingSystemActivated.targetComponentType == source.componentType
        assert self.operatingSystemActivated.targetSystemId == source.systemId
        assert self.operatingSystemActivated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActivated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemActivated.set_target_from_instance(badSource) == False
        assert self.operatingSystemActivated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemActivated.set_target_from_instance(source) == False

        self.operatingSystemActivated.lock()
        assert self.operatingSystemActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemActivated.set_target_from_component(source) == True
        assert self.operatingSystemActivated.targetId == 55
        assert self.operatingSystemActivated.targetClassUuid == source.uuid
        assert self.operatingSystemActivated.targetClassName == source.className
        assert self.operatingSystemActivated.targetClassId == 12
        assert self.operatingSystemActivated.targetClassCode == 0x120
        assert self.operatingSystemActivated.targetComponentName == source.componentName
        assert self.operatingSystemActivated.targetComponentType == source.componentType
        assert self.operatingSystemActivated.targetSystemId == source.systemId
        assert self.operatingSystemActivated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActivated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemActivated.set_target_from_component(badSource) == False
        assert self.operatingSystemActivated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemActivated.set_target_from_component(source) == False

        self.operatingSystemActivated.lock()
        assert self.operatingSystemActivated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemActivated.update({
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
        assert self.operatingSystemActivated.stateName == "isActive"
        assert self.operatingSystemActivated.oldState == "old"
        assert self.operatingSystemActivated.newState == "new"
        assert self.operatingSystemActivated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemActivated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemActivated.targetComponentName == "new component"
        assert self.operatingSystemActivated.targetComponentType == "soundCard"
        assert self.operatingSystemActivated.targetSystemId == 8
        assert self.operatingSystemActivated.targetId == 43
        assert self.operatingSystemActivated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemActivated.targetClassName == "NewTarget"
        assert self.operatingSystemActivated.targetClassId == 11
        assert self.operatingSystemActivated.targetClassCode == 257
        assert self.operatingSystemActivated.description == "updated"

        assert self.operatingSystemActivated.update({"unknownKey": 1}) == False
        assert self.operatingSystemActivated.update("not_a_dict") == False
        assert self.operatingSystemActivated.update({"readOnly": True}) == True
        assert self.operatingSystemActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemActivated.to_dict()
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
        assert data["checksum"] == self.operatingSystemActivated.checksum
        assert "checksum" not in self.operatingSystemActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemActivated(readOnly=False)
        assert target.from_dict(self.operatingSystemActivated.to_dict()) == True
        assert target == self.operatingSystemActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemActivated)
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
        assert self.operatingSystemActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemActivated.uuid == "restored-uuid"
        assert self.operatingSystemActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemActivated.checksum
        assert self.operatingSystemActivated.restore_identity({}) == False
        assert self.operatingSystemActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemActivated.clone()
            assert clone.uuid != self.operatingSystemActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemActivated = self.build_operatingSystemActivated(readOnly=True)
        assert lockedOperatingSystemActivated.unlock() == True
        assert lockedOperatingSystemActivated.instanceVersion == 2
        assert lockedOperatingSystemActivated.unlock() == False
        assert lockedOperatingSystemActivated.instanceVersion == 2
