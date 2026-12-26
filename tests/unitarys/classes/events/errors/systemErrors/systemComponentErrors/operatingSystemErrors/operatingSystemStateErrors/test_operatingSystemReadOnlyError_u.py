"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemReadOnlyError import *

class Test_operatingSystemReadOnlyError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemReadOnlyError

            attribute:
                operatingSystemReadOnlyError: class to test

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

    def build_operatingSystemReadOnlyError(self, readOnly: bool = False):
        return OperatingSystemReadOnlyError(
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
            eventType="operatingSystemReadOnlyError",
            event="operating system read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemReadOnlyError",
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
            self.operatingSystemReadOnlyError = self.build_operatingSystemReadOnlyError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemReadOnlyError, OperatingSystemReadOnlyError)
        assert isinstance(self.operatingSystemReadOnlyError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemReadOnlyError, OperatingSystemError)
        assert isinstance(self.operatingSystemReadOnlyError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemReadOnlyError, SystemComponentReadOnlyError)
        assert isinstance(self.operatingSystemReadOnlyError, SystemComponentStateError)
        assert isinstance(self.operatingSystemReadOnlyError, SystemComponentError)
        assert isinstance(self.operatingSystemReadOnlyError, SystemComponentEvent)
        assert isinstance(self.operatingSystemReadOnlyError, ClassStateError)
        assert isinstance(self.operatingSystemReadOnlyError, ClassStateEvent)
        assert isinstance(self.operatingSystemReadOnlyError, ClassError)
        assert isinstance(self.operatingSystemReadOnlyError, ClassEvent)
        assert isinstance(self.operatingSystemReadOnlyError, Error)
        assert isinstance(self.operatingSystemReadOnlyError, Event)
        assert isinstance(self.operatingSystemReadOnlyError, MainClass)
        assert isinstance(self.operatingSystemReadOnlyError, Exception)

        assert self.operatingSystemReadOnlyError.id == 1
        assert self.operatingSystemReadOnlyError.stateName == "readOnly"
        assert self.operatingSystemReadOnlyError.oldState == "False"
        assert self.operatingSystemReadOnlyError.newState == "True"
        assert self.operatingSystemReadOnlyError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemReadOnlyError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemReadOnlyError.targetComponentName == "test component"
        assert self.operatingSystemReadOnlyError.targetComponentType == "graphicCard"
        assert self.operatingSystemReadOnlyError.targetSystemId == 7
        assert self.operatingSystemReadOnlyError.targetId == 42
        assert self.operatingSystemReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemReadOnlyError.targetClassName == "TestTarget"
        assert self.operatingSystemReadOnlyError.targetClassId == 10
        assert self.operatingSystemReadOnlyError.targetClassCode == 256
        assert self.operatingSystemReadOnlyError.eventType == "operatingSystemReadOnlyError"
        assert self.operatingSystemReadOnlyError.event == "operating system read only error"
        assert self.operatingSystemReadOnlyError.classType == "OperatingSystemReadOnlyError"
        assert self.operatingSystemReadOnlyError.className == "OperatingSystemReadOnlyError"
        assert self.operatingSystemReadOnlyError.isConform == True

    def test_creation(self):
        defaultOperatingSystemReadOnlyError = OperatingSystemReadOnlyError()
        assert defaultOperatingSystemReadOnlyError.id == 0
        assert defaultOperatingSystemReadOnlyError.readOnly == True
        assert defaultOperatingSystemReadOnlyError.stateName == "readOnly"
        assert defaultOperatingSystemReadOnlyError.oldState == "True"
        assert defaultOperatingSystemReadOnlyError.newState == "False"
        assert defaultOperatingSystemReadOnlyError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemReadOnlyError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemReadOnlyError.targetComponentName == ""
        assert defaultOperatingSystemReadOnlyError.targetComponentType == ""
        assert defaultOperatingSystemReadOnlyError.targetSystemId == 0
        assert defaultOperatingSystemReadOnlyError.targetId == 0
        assert defaultOperatingSystemReadOnlyError.targetClassUuid == ""
        assert defaultOperatingSystemReadOnlyError.targetClassName == ""
        assert defaultOperatingSystemReadOnlyError.targetClassId == 0
        assert defaultOperatingSystemReadOnlyError.targetClassCode == 0
        assert defaultOperatingSystemReadOnlyError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemReadOnlyError.event == "operating system read only error"
        assert defaultOperatingSystemReadOnlyError.eventCode == 403
        assert defaultOperatingSystemReadOnlyError.eventLevel == 2
        assert defaultOperatingSystemReadOnlyError.classType == "OperatingSystemReadOnlyError"
        assert defaultOperatingSystemReadOnlyError.className == "OperatingSystemReadOnlyError"
        assert defaultOperatingSystemReadOnlyError.isConform == True

        with self.assertRaises(OperatingSystemReadOnlyError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(Error):
            raise defaultOperatingSystemReadOnlyError
        with self.assertRaises(Event):
            raise defaultOperatingSystemReadOnlyError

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
                OperatingSystemReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemReadOnlyError.to_dict()
        createdOperatingSystemReadOnlyError = OperatingSystemReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemReadOnlyError, OperatingSystemReadOnlyError)
        assert createdOperatingSystemReadOnlyError == self.operatingSystemReadOnlyError
        assert createdOperatingSystemReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemReadOnlyError = OperatingSystemReadOnlyError.__init_from_json__(self.operatingSystemReadOnlyError.to_json())
        assert isinstance(createdOperatingSystemReadOnlyError, OperatingSystemReadOnlyError)
        assert createdOperatingSystemReadOnlyError == self.operatingSystemReadOnlyError

        with self.assertRaises(TypeError):
            OperatingSystemReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemReadOnlyError = OperatingSystemReadOnlyError.__init_from_bytes__(self.operatingSystemReadOnlyError.to_bytes())
        assert isinstance(createdOperatingSystemReadOnlyError, OperatingSystemReadOnlyError)
        assert createdOperatingSystemReadOnlyError == self.operatingSystemReadOnlyError

        with self.assertRaises(TypeError):
            OperatingSystemReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemReadOnlyError, attributeName, newValue)
            assert getattr(self.operatingSystemReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemReadOnlyError, attributeName, badValue)
            assert getattr(self.operatingSystemReadOnlyError, attributeName) == newValue

            self.operatingSystemReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemReadOnlyError, attributeName, newValue)
            self.operatingSystemReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemReadOnlyError, attributeName)
            setattr(self.operatingSystemReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemReadOnlyError.check_attributes_conformity() == False
            assert self.operatingSystemReadOnlyError.isConform == False
            assert str(self.operatingSystemReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemReadOnlyError.set_target_from_instance(source) == True
        assert self.operatingSystemReadOnlyError.targetId == 55
        assert self.operatingSystemReadOnlyError.targetClassUuid == source.uuid
        assert self.operatingSystemReadOnlyError.targetClassName == source.className
        assert self.operatingSystemReadOnlyError.targetClassId == 12
        assert self.operatingSystemReadOnlyError.targetClassCode == 0x120
        assert self.operatingSystemReadOnlyError.targetComponentName == source.componentName
        assert self.operatingSystemReadOnlyError.targetComponentType == source.componentType
        assert self.operatingSystemReadOnlyError.targetSystemId == source.systemId
        assert self.operatingSystemReadOnlyError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemReadOnlyError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemReadOnlyError.set_target_from_instance(badSource) == False
        assert self.operatingSystemReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemReadOnlyError.set_target_from_instance(source) == False

        self.operatingSystemReadOnlyError.lock()
        assert self.operatingSystemReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemReadOnlyError.set_target_from_component(source) == True
        assert self.operatingSystemReadOnlyError.targetId == 55
        assert self.operatingSystemReadOnlyError.targetClassUuid == source.uuid
        assert self.operatingSystemReadOnlyError.targetClassName == source.className
        assert self.operatingSystemReadOnlyError.targetClassId == 12
        assert self.operatingSystemReadOnlyError.targetClassCode == 0x120
        assert self.operatingSystemReadOnlyError.targetComponentName == source.componentName
        assert self.operatingSystemReadOnlyError.targetComponentType == source.componentType
        assert self.operatingSystemReadOnlyError.targetSystemId == source.systemId
        assert self.operatingSystemReadOnlyError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemReadOnlyError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemReadOnlyError.set_target_from_component(badSource) == False
        assert self.operatingSystemReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemReadOnlyError.set_target_from_component(source) == False

        self.operatingSystemReadOnlyError.lock()
        assert self.operatingSystemReadOnlyError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemReadOnlyError.update({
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
        assert self.operatingSystemReadOnlyError.stateName == "isActive"
        assert self.operatingSystemReadOnlyError.oldState == "old"
        assert self.operatingSystemReadOnlyError.newState == "new"
        assert self.operatingSystemReadOnlyError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemReadOnlyError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemReadOnlyError.targetComponentName == "new component"
        assert self.operatingSystemReadOnlyError.targetComponentType == "soundCard"
        assert self.operatingSystemReadOnlyError.targetSystemId == 8
        assert self.operatingSystemReadOnlyError.targetId == 43
        assert self.operatingSystemReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemReadOnlyError.targetClassName == "NewTarget"
        assert self.operatingSystemReadOnlyError.targetClassId == 11
        assert self.operatingSystemReadOnlyError.targetClassCode == 257
        assert self.operatingSystemReadOnlyError.description == "updated"

        assert self.operatingSystemReadOnlyError.update({"unknownKey": 1}) == False
        assert self.operatingSystemReadOnlyError.update("not_a_dict") == False
        assert self.operatingSystemReadOnlyError.update({"readOnly": True}) == True
        assert self.operatingSystemReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemReadOnlyError.to_dict()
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
        assert data["checksum"] == self.operatingSystemReadOnlyError.checksum
        assert "checksum" not in self.operatingSystemReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemReadOnlyError(readOnly=False)
        assert target.from_dict(self.operatingSystemReadOnlyError.to_dict()) == True
        assert target == self.operatingSystemReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemReadOnlyError)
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
        assert self.operatingSystemReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemReadOnlyError.uuid == "restored-uuid"
        assert self.operatingSystemReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemReadOnlyError.checksum
        assert self.operatingSystemReadOnlyError.restore_identity({}) == False
        assert self.operatingSystemReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemReadOnlyError.clone()
            assert clone.uuid != self.operatingSystemReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemReadOnlyError = self.build_operatingSystemReadOnlyError(readOnly=True)
        assert lockedOperatingSystemReadOnlyError.unlock() == True
        assert lockedOperatingSystemReadOnlyError.instanceVersion == 2
        assert lockedOperatingSystemReadOnlyError.unlock() == False
        assert lockedOperatingSystemReadOnlyError.instanceVersion == 2
