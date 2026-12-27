"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemEvent import *
from classes.systems.mainSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemEvent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = SystemEvent
    target = SystemTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystem(id=70)
        instance = SystemEvent(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainSystem"
        assert instance.isConform == True
