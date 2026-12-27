"""core imports"""
from tests.commons.commonEventTests_u import *

class CommonEventTests_f:
    """
        functional tests shared by all the events and errors

            each test class of an event inherit of this class and give:
                eventClass: class to test

            test scenarios:
                1. Lifecycle (treat, untreat, update, lock, unlock)
                2. Raised then caught, with its values
                3. Transmission in dict, json and bytes, then clone
                4. Loading in an existing instance
                5. Clone, comparison (__eq__, __ne__) & diff tracking of all the attributes
                6. Failed loading then successful loading
    """

    eventClass = None

    get_attributes = CommonEventTests_u.get_attributes
    get_value = CommonEventTests_u.get_value
    build_instance = CommonEventTests_u.build_instance

    def test_scenario_lifecycle(self):
        instance = self.build_instance()

        assert instance.untreat() == True
        assert instance.processed == False
        assert instance.treat() == True
        assert instance.processed == True

        assert instance.update({"subEvent": "retryScheduled", "processed": False}) == True
        assert instance.subEvent == "retryScheduled"
        assert instance.processed == False

        assert instance.lock() == True
        assert instance.treat() == False
        assert instance.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            instance.subEvent = "forged"
        assert instance.subEvent == "retryScheduled"

        assert instance.unlock() == True
        assert instance.treat() == True


    def test_scenario_raising_and_catching(self):
        instance = self.build_instance()

        try:
            raise instance
        except self.eventClass as caughtEvent:
            assert caughtEvent is instance
            assert caughtEvent.args == (self.get_value("event"),)

            text = str(caughtEvent)
            for name in self.get_attributes():
                assert f"{name}: {self.get_value(name)}" in text, name


    def test_scenario_transmission_then_clone(self):
        source = self.build_instance()
        received = source

        # the event pass through several programs
        for _ in range(3):
            received = self.eventClass.__init_from_dict__(received.to_dict())
            received = self.eventClass.__init_from_json__(received.to_json())
            received = self.eventClass.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum
        assert received.uuid == source.uuid
        assert received.instantiationDatetime == source.instantiationDatetime
        assert received.lastModificationDatetime == source.lastModificationDatetime

        clone = received.clone(readOnly=False)
        restoredClone = self.eventClass.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_loading_in_an_existing_instance(self):
        source = self.build_instance()

        for loading, data in [("from_dict", source.to_dict()), ("from_json", source.to_json()), ("from_bytes", source.to_bytes())]:
            target = self.eventClass(readOnly=False)
            assert getattr(target, loading)(data) == True, loading
            assert target == source, loading
            assert target.checksum == source.checksum, loading


    def test_scenario_clone_and_diff_tracking(self):
        original = self.build_instance()
        clone = original.clone(readOnly=False)

        assert clone.uuid != original.uuid
        assert clone != original

        clone._uuid = original.uuid
        clone._instantiationDatetime = original.instantiationDatetime
        clone._lastModificationDatetime = original.lastModificationDatetime
        assert clone == original
        assert original.diff(clone) == {}

        # all the attributes are modified, except the instanceVersion which change at each modification
        for name in self.get_attributes():
            if name != "instanceVersion":
                setattr(clone, name, self.get_value(name, 1))

        differences = original.diff(clone)
        assert clone != original

        for name in self.get_attributes():
            if name != "instanceVersion":
                assert differences[name] == {"old": self.get_value(name), "new": self.get_value(name, 1)}, name


    def test_scenario_failed_loading_then_successful_loading(self):
        source = self.build_instance()
        target = self.eventClass(readOnly=False)
        checksum = target.checksum

        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
