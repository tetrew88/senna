"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemError import *
from classes.systems.mainSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = SystemError
    target = SystemTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystem(id=70)
        instance = SystemError(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainSystem"
        assert instance.isConform == True
