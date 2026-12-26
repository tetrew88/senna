"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemUnlocked import *

class Test_operatingSystemUnlocked_u(unittest.TestCase):
    """
        testing class of the OperatingSystemUnlocked

            attribute:
                operatingSystemUnlocked: class to test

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

    def build_operatingSystemUnlocked(self, readOnly: bool = False):
        return OperatingSystemUnlocked(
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
            eventType="operatingSystemUnlocked",
            event="operating system unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnlocked",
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
            self.operatingSystemUnlocked = self.build_operatingSystemUnlocked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemUnlocked, OperatingSystemUnlocked)
        assert isinstance(self.operatingSystemUnlocked, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemUnlocked, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemUnlocked, OperatingSystemEvent)
        assert isinstance(self.operatingSystemUnlocked, SystemComponentUnlocked)
        assert isinstance(self.operatingSystemUnlocked, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemUnlocked, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemUnlocked, SystemComponentEvent)
        assert isinstance(self.operatingSystemUnlocked, ClassStateEvent)
        assert isinstance(self.operatingSystemUnlocked, ClassEvent)
        assert isinstance(self.operatingSystemUnlocked, Event)
        assert isinstance(self.operatingSystemUnlocked, MainClass)
        assert isinstance(self.operatingSystemUnlocked, Exception)

        assert self.operatingSystemUnlocked.id == 1
        assert self.operatingSystemUnlocked.stateName == "readOnly"
        assert self.operatingSystemUnlocked.oldState == "False"
        assert self.operatingSystemUnlocked.newState == "True"
        assert self.operatingSystemUnlocked.targetOperatingSystemRelease == "11"
        assert self.operatingSystemUnlocked.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemUnlocked.targetComponentName == "test component"
        assert self.operatingSystemUnlocked.targetComponentType == "graphicCard"
        assert self.operatingSystemUnlocked.targetSystemId == 7
        assert self.operatingSystemUnlocked.targetId == 42
        assert self.operatingSystemUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemUnlocked.targetClassName == "TestTarget"
        assert self.operatingSystemUnlocked.targetClassId == 10
        assert self.operatingSystemUnlocked.targetClassCode == 256
        assert self.operatingSystemUnlocked.eventType == "operatingSystemUnlocked"
        assert self.operatingSystemUnlocked.event == "operating system unlocked"
        assert self.operatingSystemUnlocked.classType == "OperatingSystemUnlocked"
        assert self.operatingSystemUnlocked.className == "OperatingSystemUnlocked"
        assert self.operatingSystemUnlocked.isConform == True

    def test_creation(self):
        defaultOperatingSystemUnlocked = OperatingSystemUnlocked()
        assert defaultOperatingSystemUnlocked.id == 0
        assert defaultOperatingSystemUnlocked.readOnly == True
        assert defaultOperatingSystemUnlocked.stateName == "readOnly"
        assert defaultOperatingSystemUnlocked.oldState == "True"
        assert defaultOperatingSystemUnlocked.newState == "False"
        assert defaultOperatingSystemUnlocked.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemUnlocked.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemUnlocked.targetComponentName == ""
        assert defaultOperatingSystemUnlocked.targetComponentType == ""
        assert defaultOperatingSystemUnlocked.targetSystemId == 0
        assert defaultOperatingSystemUnlocked.targetId == 0
        assert defaultOperatingSystemUnlocked.targetClassUuid == ""
        assert defaultOperatingSystemUnlocked.targetClassName == ""
        assert defaultOperatingSystemUnlocked.targetClassId == 0
        assert defaultOperatingSystemUnlocked.targetClassCode == 0
        assert defaultOperatingSystemUnlocked.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemUnlocked.event == "operating system unlocked"
        assert defaultOperatingSystemUnlocked.eventCode == 0
        assert defaultOperatingSystemUnlocked.eventLevel == 0
        assert defaultOperatingSystemUnlocked.classType == "OperatingSystemUnlocked"
        assert defaultOperatingSystemUnlocked.className == "OperatingSystemUnlocked"
        assert defaultOperatingSystemUnlocked.isConform == True

        with self.assertRaises(OperatingSystemUnlocked):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemUnlocked
        with self.assertRaises(Event):
            raise defaultOperatingSystemUnlocked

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
                OperatingSystemUnlocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemUnlocked.to_dict()
        createdOperatingSystemUnlocked = OperatingSystemUnlocked.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemUnlocked, OperatingSystemUnlocked)
        assert createdOperatingSystemUnlocked == self.operatingSystemUnlocked
        assert createdOperatingSystemUnlocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemUnlocked = OperatingSystemUnlocked.__init_from_json__(self.operatingSystemUnlocked.to_json())
        assert isinstance(createdOperatingSystemUnlocked, OperatingSystemUnlocked)
        assert createdOperatingSystemUnlocked == self.operatingSystemUnlocked

        with self.assertRaises(TypeError):
            OperatingSystemUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemUnlocked = OperatingSystemUnlocked.__init_from_bytes__(self.operatingSystemUnlocked.to_bytes())
        assert isinstance(createdOperatingSystemUnlocked, OperatingSystemUnlocked)
        assert createdOperatingSystemUnlocked == self.operatingSystemUnlocked

        with self.assertRaises(TypeError):
            OperatingSystemUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemUnlocked, attributeName, newValue)
            assert getattr(self.operatingSystemUnlocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemUnlocked, attributeName, badValue)
            assert getattr(self.operatingSystemUnlocked, attributeName) == newValue

            self.operatingSystemUnlocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemUnlocked, attributeName, newValue)
            self.operatingSystemUnlocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemUnlocked.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemUnlocked, attributeName)
            setattr(self.operatingSystemUnlocked, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemUnlocked, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemUnlocked.check_attributes_conformity() == False
            assert self.operatingSystemUnlocked.isConform == False
            assert str(self.operatingSystemUnlocked) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemUnlocked, f"_{attributeName}", value)
            assert getattr(self.operatingSystemUnlocked, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemUnlocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemUnlocked.set_target_from_instance(source) == True
        assert self.operatingSystemUnlocked.targetId == 55
        assert self.operatingSystemUnlocked.targetClassUuid == source.uuid
        assert self.operatingSystemUnlocked.targetClassName == source.className
        assert self.operatingSystemUnlocked.targetClassId == 12
        assert self.operatingSystemUnlocked.targetClassCode == 0x120
        assert self.operatingSystemUnlocked.targetComponentName == source.componentName
        assert self.operatingSystemUnlocked.targetComponentType == source.componentType
        assert self.operatingSystemUnlocked.targetSystemId == source.systemId
        assert self.operatingSystemUnlocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlocked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnlocked.set_target_from_instance(badSource) == False
        assert self.operatingSystemUnlocked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnlocked.set_target_from_instance(source) == False

        self.operatingSystemUnlocked.lock()
        assert self.operatingSystemUnlocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemUnlocked.set_target_from_component(source) == True
        assert self.operatingSystemUnlocked.targetId == 55
        assert self.operatingSystemUnlocked.targetClassUuid == source.uuid
        assert self.operatingSystemUnlocked.targetClassName == source.className
        assert self.operatingSystemUnlocked.targetClassId == 12
        assert self.operatingSystemUnlocked.targetClassCode == 0x120
        assert self.operatingSystemUnlocked.targetComponentName == source.componentName
        assert self.operatingSystemUnlocked.targetComponentType == source.componentType
        assert self.operatingSystemUnlocked.targetSystemId == source.systemId
        assert self.operatingSystemUnlocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlocked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnlocked.set_target_from_component(badSource) == False
        assert self.operatingSystemUnlocked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnlocked.set_target_from_component(source) == False

        self.operatingSystemUnlocked.lock()
        assert self.operatingSystemUnlocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemUnlocked.update({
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
        assert self.operatingSystemUnlocked.stateName == "isActive"
        assert self.operatingSystemUnlocked.oldState == "old"
        assert self.operatingSystemUnlocked.newState == "new"
        assert self.operatingSystemUnlocked.targetOperatingSystemRelease == "12"
        assert self.operatingSystemUnlocked.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemUnlocked.targetComponentName == "new component"
        assert self.operatingSystemUnlocked.targetComponentType == "soundCard"
        assert self.operatingSystemUnlocked.targetSystemId == 8
        assert self.operatingSystemUnlocked.targetId == 43
        assert self.operatingSystemUnlocked.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemUnlocked.targetClassName == "NewTarget"
        assert self.operatingSystemUnlocked.targetClassId == 11
        assert self.operatingSystemUnlocked.targetClassCode == 257
        assert self.operatingSystemUnlocked.description == "updated"

        assert self.operatingSystemUnlocked.update({"unknownKey": 1}) == False
        assert self.operatingSystemUnlocked.update("not_a_dict") == False
        assert self.operatingSystemUnlocked.update({"readOnly": True}) == True
        assert self.operatingSystemUnlocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemUnlocked.to_dict()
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
        assert data["checksum"] == self.operatingSystemUnlocked.checksum
        assert "checksum" not in self.operatingSystemUnlocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemUnlocked(readOnly=False)
        assert target.from_dict(self.operatingSystemUnlocked.to_dict()) == True
        assert target == self.operatingSystemUnlocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemUnlocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemUnlocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemUnlocked)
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
        assert self.operatingSystemUnlocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemUnlocked.uuid == "restored-uuid"
        assert self.operatingSystemUnlocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemUnlocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemUnlocked.checksum
        assert self.operatingSystemUnlocked.restore_identity({}) == False
        assert self.operatingSystemUnlocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemUnlocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemUnlocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemUnlocked.clone()
            assert clone.uuid != self.operatingSystemUnlocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemUnlocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemUnlocked = self.build_operatingSystemUnlocked(readOnly=True)
        assert lockedOperatingSystemUnlocked.unlock() == True
        assert lockedOperatingSystemUnlocked.instanceVersion == 2
        assert lockedOperatingSystemUnlocked.unlock() == False
        assert lockedOperatingSystemUnlocked.instanceVersion == 2
