"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedCheckOperatingSystemConformity import *

class Test_failedCheckOperatingSystemConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemConformity

            attribute:
                failedCheckOperatingSystemConformity: class to test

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

    def build_failedCheckOperatingSystemConformity(self, readOnly: bool = False):
        return FailedCheckOperatingSystemConformity(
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
            eventType="failedCheckOperatingSystemConformity",
            event="failed check operating system conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemConformity",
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
            self.failedCheckOperatingSystemConformity = self.build_failedCheckOperatingSystemConformity()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckOperatingSystemConformity, FailedCheckOperatingSystemConformity)
        assert isinstance(self.failedCheckOperatingSystemConformity, OperatingSystemStateError)
        assert isinstance(self.failedCheckOperatingSystemConformity, OperatingSystemError)
        assert isinstance(self.failedCheckOperatingSystemConformity, OperatingSystemEvent)
        assert isinstance(self.failedCheckOperatingSystemConformity, FailedCheckSystemComponentConformity)
        assert isinstance(self.failedCheckOperatingSystemConformity, SystemComponentStateError)
        assert isinstance(self.failedCheckOperatingSystemConformity, SystemComponentError)
        assert isinstance(self.failedCheckOperatingSystemConformity, SystemComponentEvent)
        assert isinstance(self.failedCheckOperatingSystemConformity, ClassStateError)
        assert isinstance(self.failedCheckOperatingSystemConformity, ClassStateEvent)
        assert isinstance(self.failedCheckOperatingSystemConformity, ClassError)
        assert isinstance(self.failedCheckOperatingSystemConformity, ClassEvent)
        assert isinstance(self.failedCheckOperatingSystemConformity, Error)
        assert isinstance(self.failedCheckOperatingSystemConformity, Event)
        assert isinstance(self.failedCheckOperatingSystemConformity, MainClass)
        assert isinstance(self.failedCheckOperatingSystemConformity, Exception)

        assert self.failedCheckOperatingSystemConformity.id == 1
        assert self.failedCheckOperatingSystemConformity.stateName == "readOnly"
        assert self.failedCheckOperatingSystemConformity.oldState == "False"
        assert self.failedCheckOperatingSystemConformity.newState == "True"
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemRelease == "11"
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCheckOperatingSystemConformity.targetComponentName == "test component"
        assert self.failedCheckOperatingSystemConformity.targetComponentType == "graphicCard"
        assert self.failedCheckOperatingSystemConformity.targetSystemId == 7
        assert self.failedCheckOperatingSystemConformity.targetId == 42
        assert self.failedCheckOperatingSystemConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckOperatingSystemConformity.targetClassName == "TestTarget"
        assert self.failedCheckOperatingSystemConformity.targetClassId == 10
        assert self.failedCheckOperatingSystemConformity.targetClassCode == 256
        assert self.failedCheckOperatingSystemConformity.eventType == "failedCheckOperatingSystemConformity"
        assert self.failedCheckOperatingSystemConformity.event == "failed check operating system conformity"
        assert self.failedCheckOperatingSystemConformity.classType == "FailedCheckOperatingSystemConformity"
        assert self.failedCheckOperatingSystemConformity.className == "FailedCheckOperatingSystemConformity"
        assert self.failedCheckOperatingSystemConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckOperatingSystemConformity = FailedCheckOperatingSystemConformity()
        assert defaultFailedCheckOperatingSystemConformity.id == 0
        assert defaultFailedCheckOperatingSystemConformity.readOnly == True
        assert defaultFailedCheckOperatingSystemConformity.stateName == "isConform"
        assert defaultFailedCheckOperatingSystemConformity.oldState == "False"
        assert defaultFailedCheckOperatingSystemConformity.newState == "True"
        assert defaultFailedCheckOperatingSystemConformity.targetOperatingSystemRelease == ""
        assert defaultFailedCheckOperatingSystemConformity.targetOperatingSystemVersion == ""
        assert defaultFailedCheckOperatingSystemConformity.targetComponentName == ""
        assert defaultFailedCheckOperatingSystemConformity.targetComponentType == ""
        assert defaultFailedCheckOperatingSystemConformity.targetSystemId == 0
        assert defaultFailedCheckOperatingSystemConformity.targetId == 0
        assert defaultFailedCheckOperatingSystemConformity.targetClassUuid == ""
        assert defaultFailedCheckOperatingSystemConformity.targetClassName == ""
        assert defaultFailedCheckOperatingSystemConformity.targetClassId == 0
        assert defaultFailedCheckOperatingSystemConformity.targetClassCode == 0
        assert defaultFailedCheckOperatingSystemConformity.eventType == "operatingSystemStateError"
        assert defaultFailedCheckOperatingSystemConformity.event == "failed check operating system conformity"
        assert defaultFailedCheckOperatingSystemConformity.eventCode == 500
        assert defaultFailedCheckOperatingSystemConformity.eventLevel == 2
        assert defaultFailedCheckOperatingSystemConformity.classType == "FailedCheckOperatingSystemConformity"
        assert defaultFailedCheckOperatingSystemConformity.className == "FailedCheckOperatingSystemConformity"
        assert defaultFailedCheckOperatingSystemConformity.isConform == True

        with self.assertRaises(FailedCheckOperatingSystemConformity):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckOperatingSystemConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckOperatingSystemConformity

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
                FailedCheckOperatingSystemConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckOperatingSystemConformity.to_dict()
        createdFailedCheckOperatingSystemConformity = FailedCheckOperatingSystemConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckOperatingSystemConformity, FailedCheckOperatingSystemConformity)
        assert createdFailedCheckOperatingSystemConformity == self.failedCheckOperatingSystemConformity
        assert createdFailedCheckOperatingSystemConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckOperatingSystemConformity = FailedCheckOperatingSystemConformity.__init_from_json__(self.failedCheckOperatingSystemConformity.to_json())
        assert isinstance(createdFailedCheckOperatingSystemConformity, FailedCheckOperatingSystemConformity)
        assert createdFailedCheckOperatingSystemConformity == self.failedCheckOperatingSystemConformity

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckOperatingSystemConformity = FailedCheckOperatingSystemConformity.__init_from_bytes__(self.failedCheckOperatingSystemConformity.to_bytes())
        assert isinstance(createdFailedCheckOperatingSystemConformity, FailedCheckOperatingSystemConformity)
        assert createdFailedCheckOperatingSystemConformity == self.failedCheckOperatingSystemConformity

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckOperatingSystemConformity, attributeName, newValue)
            assert getattr(self.failedCheckOperatingSystemConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckOperatingSystemConformity, attributeName, badValue)
            assert getattr(self.failedCheckOperatingSystemConformity, attributeName) == newValue

            self.failedCheckOperatingSystemConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckOperatingSystemConformity, attributeName, newValue)
            self.failedCheckOperatingSystemConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckOperatingSystemConformity.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckOperatingSystemConformity, attributeName)
            setattr(self.failedCheckOperatingSystemConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckOperatingSystemConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckOperatingSystemConformity.check_attributes_conformity() == False
            assert self.failedCheckOperatingSystemConformity.isConform == False
            assert str(self.failedCheckOperatingSystemConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckOperatingSystemConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckOperatingSystemConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckOperatingSystemConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemConformity.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemConformity.targetId == 55
        assert self.failedCheckOperatingSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemConformity.targetClassName == source.className
        assert self.failedCheckOperatingSystemConformity.targetClassId == 12
        assert self.failedCheckOperatingSystemConformity.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemConformity.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemConformity.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemConformity.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckOperatingSystemConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemConformity.set_target_from_instance(source) == False

        self.failedCheckOperatingSystemConformity.lock()
        assert self.failedCheckOperatingSystemConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemConformity.set_target_from_component(source) == True
        assert self.failedCheckOperatingSystemConformity.targetId == 55
        assert self.failedCheckOperatingSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemConformity.targetClassName == source.className
        assert self.failedCheckOperatingSystemConformity.targetClassId == 12
        assert self.failedCheckOperatingSystemConformity.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemConformity.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemConformity.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemConformity.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemConformity.set_target_from_component(badSource) == False
        assert self.failedCheckOperatingSystemConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemConformity.set_target_from_component(source) == False

        self.failedCheckOperatingSystemConformity.lock()
        assert self.failedCheckOperatingSystemConformity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckOperatingSystemConformity.update({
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
        assert self.failedCheckOperatingSystemConformity.stateName == "isActive"
        assert self.failedCheckOperatingSystemConformity.oldState == "old"
        assert self.failedCheckOperatingSystemConformity.newState == "new"
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemRelease == "12"
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCheckOperatingSystemConformity.targetComponentName == "new component"
        assert self.failedCheckOperatingSystemConformity.targetComponentType == "soundCard"
        assert self.failedCheckOperatingSystemConformity.targetSystemId == 8
        assert self.failedCheckOperatingSystemConformity.targetId == 43
        assert self.failedCheckOperatingSystemConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckOperatingSystemConformity.targetClassName == "NewTarget"
        assert self.failedCheckOperatingSystemConformity.targetClassId == 11
        assert self.failedCheckOperatingSystemConformity.targetClassCode == 257
        assert self.failedCheckOperatingSystemConformity.description == "updated"

        assert self.failedCheckOperatingSystemConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckOperatingSystemConformity.update("not_a_dict") == False
        assert self.failedCheckOperatingSystemConformity.update({"readOnly": True}) == True
        assert self.failedCheckOperatingSystemConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckOperatingSystemConformity.to_dict()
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
        assert data["checksum"] == self.failedCheckOperatingSystemConformity.checksum
        assert "checksum" not in self.failedCheckOperatingSystemConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckOperatingSystemConformity(readOnly=False)
        assert target.from_dict(self.failedCheckOperatingSystemConformity.to_dict()) == True
        assert target == self.failedCheckOperatingSystemConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckOperatingSystemConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckOperatingSystemConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckOperatingSystemConformity)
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
        assert self.failedCheckOperatingSystemConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckOperatingSystemConformity.uuid == "restored-uuid"
        assert self.failedCheckOperatingSystemConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckOperatingSystemConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckOperatingSystemConformity.checksum
        assert self.failedCheckOperatingSystemConformity.restore_identity({}) == False
        assert self.failedCheckOperatingSystemConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckOperatingSystemConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckOperatingSystemConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckOperatingSystemConformity.clone()
            assert clone.uuid != self.failedCheckOperatingSystemConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckOperatingSystemConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckOperatingSystemConformity = self.build_failedCheckOperatingSystemConformity(readOnly=True)
        assert lockedFailedCheckOperatingSystemConformity.unlock() == True
        assert lockedFailedCheckOperatingSystemConformity.instanceVersion == 2
        assert lockedFailedCheckOperatingSystemConformity.unlock() == False
        assert lockedFailedCheckOperatingSystemConformity.instanceVersion == 2
