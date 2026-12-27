"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorEvent import *
from classes.systems.systemComponents.processors.mainProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorEvent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = ProcessorEvent
    target = ProcessorTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainProcessor(id=70)
        instance = ProcessorEvent(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainProcessor"
        assert instance.isConform == True
