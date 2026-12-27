"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *
from classes.systems.systemComponents.mainSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = SystemComponentError
    target = SystemComponentTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystemComponent(id=70)
        instance = SystemComponentError(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainSystemComponent"
        assert instance.isConform == True
