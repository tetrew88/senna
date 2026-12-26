"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveResetted import *

class Test_operatingSystemTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTimeToLiveResetted

            attribute:
                operatingSystemTimeToLiveResetted: class to test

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

    def build_operatingSystemTimeToLiveResetted(self, readOnly: bool = False):
        return OperatingSystemTimeToLiveResetted(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="operatingSystemTimeToLiveResetted",
            event="operating system time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTimeToLiveResetted",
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
            self.operatingSystemTimeToLiveResetted = self.build_operatingSystemTimeToLiveResetted()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTimeToLiveResetted, OperatingSystemTimeToLiveResetted)
        assert isinstance(self.operatingSystemTimeToLiveResetted, OperatingSystemTimeToLiveUpdated)
        assert isinstance(self.operatingSystemTimeToLiveResetted, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert isinstance(self.operatingSystemTimeToLiveResetted, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.operatingSystemTimeToLiveResetted, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, SystemComponentEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, ClassEvent)
        assert isinstance(self.operatingSystemTimeToLiveResetted, Event)
        assert isinstance(self.operatingSystemTimeToLiveResetted, MainClass)
        assert isinstance(self.operatingSystemTimeToLiveResetted, Exception)

        assert self.operatingSystemTimeToLiveResetted.id == 1
        assert self.operatingSystemTimeToLiveResetted.oldTimeToLive == 10
        assert self.operatingSystemTimeToLiveResetted.newTimeToLive == 30
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTimeToLiveResetted.targetComponentName == "test component"
        assert self.operatingSystemTimeToLiveResetted.targetComponentType == "graphicCard"
        assert self.operatingSystemTimeToLiveResetted.targetSystemId == 7
        assert self.operatingSystemTimeToLiveResetted.targetId == 42
        assert self.operatingSystemTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.operatingSystemTimeToLiveResetted.targetClassId == 10
        assert self.operatingSystemTimeToLiveResetted.targetClassCode == 256
        assert self.operatingSystemTimeToLiveResetted.eventType == "operatingSystemTimeToLiveResetted"
        assert self.operatingSystemTimeToLiveResetted.event == "operating system time to live resetted"
        assert self.operatingSystemTimeToLiveResetted.classType == "OperatingSystemTimeToLiveResetted"
        assert self.operatingSystemTimeToLiveResetted.className == "OperatingSystemTimeToLiveResetted"
        assert self.operatingSystemTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultOperatingSystemTimeToLiveResetted = OperatingSystemTimeToLiveResetted()
        assert defaultOperatingSystemTimeToLiveResetted.id == 0
        assert defaultOperatingSystemTimeToLiveResetted.readOnly == True
        assert defaultOperatingSystemTimeToLiveResetted.oldTimeToLive == 0
        assert defaultOperatingSystemTimeToLiveResetted.newTimeToLive == 0
        assert defaultOperatingSystemTimeToLiveResetted.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetComponentName == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetComponentType == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetSystemId == 0
        assert defaultOperatingSystemTimeToLiveResetted.targetId == 0
        assert defaultOperatingSystemTimeToLiveResetted.targetClassUuid == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetClassName == ""
        assert defaultOperatingSystemTimeToLiveResetted.targetClassId == 0
        assert defaultOperatingSystemTimeToLiveResetted.targetClassCode == 0
        assert defaultOperatingSystemTimeToLiveResetted.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemTimeToLiveResetted.event == "operating system time to live resetted"
        assert defaultOperatingSystemTimeToLiveResetted.eventCode == 0
        assert defaultOperatingSystemTimeToLiveResetted.eventLevel == 0
        assert defaultOperatingSystemTimeToLiveResetted.classType == "OperatingSystemTimeToLiveResetted"
        assert defaultOperatingSystemTimeToLiveResetted.className == "OperatingSystemTimeToLiveResetted"
        assert defaultOperatingSystemTimeToLiveResetted.isConform == True

        with self.assertRaises(OperatingSystemTimeToLiveResetted):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(OperatingSystemTimeToLiveUpdated):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultOperatingSystemTimeToLiveResetted

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                OperatingSystemTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTimeToLiveResetted.to_dict()
        createdOperatingSystemTimeToLiveResetted = OperatingSystemTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTimeToLiveResetted, OperatingSystemTimeToLiveResetted)
        assert createdOperatingSystemTimeToLiveResetted == self.operatingSystemTimeToLiveResetted
        assert createdOperatingSystemTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTimeToLiveResetted = OperatingSystemTimeToLiveResetted.__init_from_json__(self.operatingSystemTimeToLiveResetted.to_json())
        assert isinstance(createdOperatingSystemTimeToLiveResetted, OperatingSystemTimeToLiveResetted)
        assert createdOperatingSystemTimeToLiveResetted == self.operatingSystemTimeToLiveResetted

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTimeToLiveResetted = OperatingSystemTimeToLiveResetted.__init_from_bytes__(self.operatingSystemTimeToLiveResetted.to_bytes())
        assert isinstance(createdOperatingSystemTimeToLiveResetted, OperatingSystemTimeToLiveResetted)
        assert createdOperatingSystemTimeToLiveResetted == self.operatingSystemTimeToLiveResetted

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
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
            setattr(self.operatingSystemTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.operatingSystemTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.operatingSystemTimeToLiveResetted, attributeName) == newValue

            self.operatingSystemTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTimeToLiveResetted, attributeName, newValue)
            self.operatingSystemTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTimeToLiveResetted.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
            value = getattr(self.operatingSystemTimeToLiveResetted, attributeName)
            setattr(self.operatingSystemTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTimeToLiveResetted.check_attributes_conformity() == False
            assert self.operatingSystemTimeToLiveResetted.isConform == False
            assert str(self.operatingSystemTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.operatingSystemTimeToLiveResetted.targetId == 55
        assert self.operatingSystemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveResetted.targetClassName == source.className
        assert self.operatingSystemTimeToLiveResetted.targetClassId == 12
        assert self.operatingSystemTimeToLiveResetted.targetClassCode == 0x120
        assert self.operatingSystemTimeToLiveResetted.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveResetted.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveResetted.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemVersion == source.operatingSystemVersion
        assert self.operatingSystemTimeToLiveResetted.oldTimeToLive == 90
        assert self.operatingSystemTimeToLiveResetted.newTimeToLive == 90

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.operatingSystemTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(source) == False

        self.operatingSystemTimeToLiveResetted.lock()
        assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.operatingSystemTimeToLiveResetted.set_target_from_component(source) == True
        assert self.operatingSystemTimeToLiveResetted.targetId == 55
        assert self.operatingSystemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveResetted.targetClassName == source.className
        assert self.operatingSystemTimeToLiveResetted.targetClassId == 12
        assert self.operatingSystemTimeToLiveResetted.targetClassCode == 0x120
        assert self.operatingSystemTimeToLiveResetted.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveResetted.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveResetted.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemVersion == source.operatingSystemVersion
        assert self.operatingSystemTimeToLiveResetted.oldTimeToLive == 90
        assert self.operatingSystemTimeToLiveResetted.newTimeToLive == 90

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTimeToLiveResetted.set_target_from_component(badSource) == False
        assert self.operatingSystemTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTimeToLiveResetted.set_target_from_component(source) == False

        self.operatingSystemTimeToLiveResetted.lock()
        assert self.operatingSystemTimeToLiveResetted.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTimeToLiveResetted.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.operatingSystemTimeToLiveResetted.oldTimeToLive == 20
        assert self.operatingSystemTimeToLiveResetted.newTimeToLive == 40
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTimeToLiveResetted.targetComponentName == "new component"
        assert self.operatingSystemTimeToLiveResetted.targetComponentType == "soundCard"
        assert self.operatingSystemTimeToLiveResetted.targetSystemId == 8
        assert self.operatingSystemTimeToLiveResetted.targetId == 43
        assert self.operatingSystemTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.operatingSystemTimeToLiveResetted.targetClassId == 11
        assert self.operatingSystemTimeToLiveResetted.targetClassCode == 257
        assert self.operatingSystemTimeToLiveResetted.description == "updated"

        assert self.operatingSystemTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.operatingSystemTimeToLiveResetted.update("not_a_dict") == False
        assert self.operatingSystemTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.operatingSystemTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTimeToLiveResetted.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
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
        assert data["checksum"] == self.operatingSystemTimeToLiveResetted.checksum
        assert "checksum" not in self.operatingSystemTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.operatingSystemTimeToLiveResetted.to_dict()) == True
        assert target == self.operatingSystemTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTimeToLiveResetted)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.operatingSystemTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTimeToLiveResetted.uuid == "restored-uuid"
        assert self.operatingSystemTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTimeToLiveResetted.checksum
        assert self.operatingSystemTimeToLiveResetted.restore_identity({}) == False
        assert self.operatingSystemTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTimeToLiveResetted.clone()
            assert clone.uuid != self.operatingSystemTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTimeToLiveResetted = self.build_operatingSystemTimeToLiveResetted(readOnly=True)
        assert lockedOperatingSystemTimeToLiveResetted.unlock() == True
        assert lockedOperatingSystemTimeToLiveResetted.instanceVersion == 2
        assert lockedOperatingSystemTimeToLiveResetted.unlock() == False
        assert lockedOperatingSystemTimeToLiveResetted.instanceVersion == 2
