"""extra import"""
import tempfile

"""core imports"""
from tests.commons.commonEventTests_f import *
from tests.commons.testHelpers.testTargets import *

class CommonTargetEventTests_f(CommonEventTests_f):
    """
        functional tests shared by all the events and errors which have a target

            heritage:
                CommonEventTests_f

            each test class of an event with a target inherit of this class and give also:
                target: target of the class to test (see testTargets.py)

            test scenarios:
                1. Target binding, then lock and unlock
                2. Real target which change (file created, damaged, repaired...), the event is transmitted at each step
    """

    target = MainClassTarget()

    def test_scenario_target_binding(self):
        instance = self.build_instance()
        source = self.target.build_source()

        assert instance.set_target_from_instance(source) == True
        assert instance.targetId == 55
        assert instance.treat() == True

        assert instance.lock() == True
        assert instance.set_target_from_instance(source) == False
        assert instance.update({"targetId": 1}) == False
        assert instance.targetId == 55

        assert instance.unlock() == True
        assert instance.update({"targetId": 1}) == True
        assert instance.targetId == 1


    def test_scenario_real_target(self):
        instance = self.eventClass(readOnly=False)

        with tempfile.TemporaryDirectory() as directory:
            for step, source, awaitedValues in self.target.get_real_sources(directory):
                assert instance.set_target_from_instance(source) == True, step

                received = self.eventClass.__init_from_bytes__(instance.to_bytes())
                assert received == instance, step
                assert received.targetClassUuid == source.uuid, step

                for name, awaitedValue in awaitedValues.items():
                    assert getattr(received, name) == awaitedValue, (step, name)
