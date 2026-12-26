"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemLocked import *

class Test_operatingSystemLocked_u(unittest.TestCase):
    """
        testing class of the OperatingSystemLocked

            attribute:
                operatingSystemLocked: class to test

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

    def build_operatingSystemLocked(self, readOnly: bool = False):
        return OperatingSystemLocked(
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
            eventType="operatingSystemLocked",
            event="operating system locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLocked",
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
            self.operatingSystemLocked = self.build_operatingSystemLocked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemLocked, OperatingSystemLocked)
        assert isinstance(self.operatingSystemLocked, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemLocked, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemLocked, OperatingSystemEvent)
        assert isinstance(self.operatingSystemLocked, SystemComponentLocked)
        assert isinstance(self.operatingSystemLocked, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemLocked, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemLocked, SystemComponentEvent)
        assert isinstance(self.operatingSystemLocked, ClassStateEvent)
        assert isinstance(self.operatingSystemLocked, ClassEvent)
        assert isinstance(self.operatingSystemLocked, Event)
        assert isinstance(self.operatingSystemLocked, MainClass)
        assert isinstance(self.operatingSystemLocked, Exception)

        assert self.operatingSystemLocked.id == 1
        assert self.operatingSystemLocked.stateName == "readOnly"
        assert self.operatingSystemLocked.oldState == "False"
        assert self.operatingSystemLocked.newState == "True"
        assert self.operatingSystemLocked.targetOperatingSystemRelease == "11"
        assert self.operatingSystemLocked.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemLocked.targetComponentName == "test component"
        assert self.operatingSystemLocked.targetComponentType == "graphicCard"
        assert self.operatingSystemLocked.targetSystemId == 7
        assert self.operatingSystemLocked.targetId == 42
        assert self.operatingSystemLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemLocked.targetClassName == "TestTarget"
        assert self.operatingSystemLocked.targetClassId == 10
        assert self.operatingSystemLocked.targetClassCode == 256
        assert self.operatingSystemLocked.eventType == "operatingSystemLocked"
        assert self.operatingSystemLocked.event == "operating system locked"
        assert self.operatingSystemLocked.classType == "OperatingSystemLocked"
        assert self.operatingSystemLocked.className == "OperatingSystemLocked"
        assert self.operatingSystemLocked.isConform == True

    def test_creation(self):
        defaultOperatingSystemLocked = OperatingSystemLocked()
        assert defaultOperatingSystemLocked.id == 0
        assert defaultOperatingSystemLocked.readOnly == True
        assert defaultOperatingSystemLocked.stateName == "readOnly"
        assert defaultOperatingSystemLocked.oldState == "False"
        assert defaultOperatingSystemLocked.newState == "True"
        assert defaultOperatingSystemLocked.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemLocked.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemLocked.targetComponentName == ""
        assert defaultOperatingSystemLocked.targetComponentType == ""
        assert defaultOperatingSystemLocked.targetSystemId == 0
        assert defaultOperatingSystemLocked.targetId == 0
        assert defaultOperatingSystemLocked.targetClassUuid == ""
        assert defaultOperatingSystemLocked.targetClassName == ""
        assert defaultOperatingSystemLocked.targetClassId == 0
        assert defaultOperatingSystemLocked.targetClassCode == 0
        assert defaultOperatingSystemLocked.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemLocked.event == "operating system locked"
        assert defaultOperatingSystemLocked.eventCode == 0
        assert defaultOperatingSystemLocked.eventLevel == 0
        assert defaultOperatingSystemLocked.classType == "OperatingSystemLocked"
        assert defaultOperatingSystemLocked.className == "OperatingSystemLocked"
        assert defaultOperatingSystemLocked.isConform == True

        with self.assertRaises(OperatingSystemLocked):
            raise defaultOperatingSystemLocked
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemLocked
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(SystemComponentLocked):
            raise defaultOperatingSystemLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemLocked
        with self.assertRaises(Event):
            raise defaultOperatingSystemLocked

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
                OperatingSystemLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemLocked.to_dict()
        createdOperatingSystemLocked = OperatingSystemLocked.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemLocked, OperatingSystemLocked)
        assert createdOperatingSystemLocked == self.operatingSystemLocked
        assert createdOperatingSystemLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemLocked = OperatingSystemLocked.__init_from_json__(self.operatingSystemLocked.to_json())
        assert isinstance(createdOperatingSystemLocked, OperatingSystemLocked)
        assert createdOperatingSystemLocked == self.operatingSystemLocked

        with self.assertRaises(TypeError):
            OperatingSystemLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemLocked = OperatingSystemLocked.__init_from_bytes__(self.operatingSystemLocked.to_bytes())
        assert isinstance(createdOperatingSystemLocked, OperatingSystemLocked)
        assert createdOperatingSystemLocked == self.operatingSystemLocked

        with self.assertRaises(TypeError):
            OperatingSystemLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemLocked, attributeName, newValue)
            assert getattr(self.operatingSystemLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemLocked, attributeName, badValue)
            assert getattr(self.operatingSystemLocked, attributeName) == newValue

            self.operatingSystemLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLocked, attributeName, newValue)
            self.operatingSystemLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemLocked.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemLocked, attributeName)
            setattr(self.operatingSystemLocked, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemLocked, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemLocked.check_attributes_conformity() == False
            assert self.operatingSystemLocked.isConform == False
            assert str(self.operatingSystemLocked) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemLocked, f"_{attributeName}", value)
            assert getattr(self.operatingSystemLocked, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemLocked.set_target_from_instance(source) == True
        assert self.operatingSystemLocked.targetId == 55
        assert self.operatingSystemLocked.targetClassUuid == source.uuid
        assert self.operatingSystemLocked.targetClassName == source.className
        assert self.operatingSystemLocked.targetClassId == 12
        assert self.operatingSystemLocked.targetClassCode == 0x120
        assert self.operatingSystemLocked.targetComponentName == source.componentName
        assert self.operatingSystemLocked.targetComponentType == source.componentType
        assert self.operatingSystemLocked.targetSystemId == source.systemId
        assert self.operatingSystemLocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLocked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLocked.set_target_from_instance(badSource) == False
        assert self.operatingSystemLocked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLocked.set_target_from_instance(source) == False

        self.operatingSystemLocked.lock()
        assert self.operatingSystemLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemLocked.set_target_from_component(source) == True
        assert self.operatingSystemLocked.targetId == 55
        assert self.operatingSystemLocked.targetClassUuid == source.uuid
        assert self.operatingSystemLocked.targetClassName == source.className
        assert self.operatingSystemLocked.targetClassId == 12
        assert self.operatingSystemLocked.targetClassCode == 0x120
        assert self.operatingSystemLocked.targetComponentName == source.componentName
        assert self.operatingSystemLocked.targetComponentType == source.componentType
        assert self.operatingSystemLocked.targetSystemId == source.systemId
        assert self.operatingSystemLocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLocked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLocked.set_target_from_component(badSource) == False
        assert self.operatingSystemLocked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLocked.set_target_from_component(source) == False

        self.operatingSystemLocked.lock()
        assert self.operatingSystemLocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemLocked.update({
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
        assert self.operatingSystemLocked.stateName == "isActive"
        assert self.operatingSystemLocked.oldState == "old"
        assert self.operatingSystemLocked.newState == "new"
        assert self.operatingSystemLocked.targetOperatingSystemRelease == "12"
        assert self.operatingSystemLocked.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemLocked.targetComponentName == "new component"
        assert self.operatingSystemLocked.targetComponentType == "soundCard"
        assert self.operatingSystemLocked.targetSystemId == 8
        assert self.operatingSystemLocked.targetId == 43
        assert self.operatingSystemLocked.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemLocked.targetClassName == "NewTarget"
        assert self.operatingSystemLocked.targetClassId == 11
        assert self.operatingSystemLocked.targetClassCode == 257
        assert self.operatingSystemLocked.description == "updated"

        assert self.operatingSystemLocked.update({"unknownKey": 1}) == False
        assert self.operatingSystemLocked.update("not_a_dict") == False
        assert self.operatingSystemLocked.update({"readOnly": True}) == True
        assert self.operatingSystemLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemLocked.to_dict()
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
        assert data["checksum"] == self.operatingSystemLocked.checksum
        assert "checksum" not in self.operatingSystemLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemLocked(readOnly=False)
        assert target.from_dict(self.operatingSystemLocked.to_dict()) == True
        assert target == self.operatingSystemLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemLocked)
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
        assert self.operatingSystemLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemLocked.uuid == "restored-uuid"
        assert self.operatingSystemLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemLocked.checksum
        assert self.operatingSystemLocked.restore_identity({}) == False
        assert self.operatingSystemLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemLocked.clone()
            assert clone.uuid != self.operatingSystemLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemLocked = self.build_operatingSystemLocked(readOnly=True)
        assert lockedOperatingSystemLocked.unlock() == True
        assert lockedOperatingSystemLocked.instanceVersion == 2
        assert lockedOperatingSystemLocked.unlock() == False
        assert lockedOperatingSystemLocked.instanceVersion == 2
