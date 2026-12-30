"""core imports"""
from classes.events.classEvents.classEvent import ClassEvent
from tests.commons.commonEventTests_u import *
from tests.commons.testHelpers.testTargets import *

class CommonTargetEventTests_u(CommonEventTests_u):
    """
        unitary tests shared by all the events and errors which have a target

            heritage:
                CommonEventTests_u

            each test class of an event with a target inherit of this class and give also:
                target: target of the class to test (see testTargets.py)
                copiedAttributes: other attributes copied from the target (attribute of the event: attribute of the target)

            test list:
                set the target with each method (set_target_from_instance, set_target_from_file...)
                refused targets
                locked event
    """

    target = MainClassTarget()
    copiedAttributes = {}

    def get_target_default_values(self):
        return self.target.defaultValues

    def check_target(self, instance, source):
        """
            method used for check that the attributes of the source are copied, and that nothing else is modified
        """
        awaitedValues = self.target.get_awaited_values(source)

        for name, sourceName in self.copiedAttributes.items():
            awaitedValues[name] = getattr(source, sourceName)

        for name in self.get_attributes():
            # the instanceVersion change at each modification
            if name != "instanceVersion":
                assert getattr(instance, name) == awaitedValues.get(name, self.get_value(name)), name


    def test_set_target(self):
        for methodName in self.target.setTargetMethods:
            instance = self.build_instance()
            source = self.target.build_source()

            assert getattr(instance, methodName)(source) == True, methodName
            self.check_target(instance, source)
            assert instance.isConform == True, methodName


    def test_set_target_refusals(self):
        checksum = self.instance.checksum

        for methodName in self.target.setTargetMethods:
            setTarget = getattr(self.instance, methodName)

            for refusedSource in self.target.get_refused_sources():
                assert setTarget(refusedSource) == False, (methodName, refusedSource)

            for name in self.target.corruptedAttributes:
                corruptedSource = self.target.build_source()
                setattr(corruptedSource, name, object())
                assert setTarget(corruptedSource) == False, (methodName, name)

            assert self.instance.checksum == checksum, methodName


    def test_set_target_failure_of_the_mother(self):
        # ClassEvent copy the first attributes of the target: when it fail, the event must fail too
        if self.target.targetClass != MainClass:
            checksum = self.instance.checksum

            with mock.patch.object(ClassEvent, "set_target_from_instance", return_value=False):
                for methodName in self.target.setTargetMethods:
                    assert getattr(self.instance, methodName)(self.target.build_source()) == False, methodName

            assert self.instance.checksum == checksum


    def test_set_target_locked(self):
        self.instance.lock()
        checksum = self.instance.checksum

        for methodName in self.target.setTargetMethods:
            assert getattr(self.instance, methodName)(self.target.build_source()) == False, methodName

        assert self.instance.checksum == checksum
