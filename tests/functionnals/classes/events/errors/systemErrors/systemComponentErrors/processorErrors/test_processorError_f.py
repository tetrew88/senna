"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorError import *
from classes.systems.systemComponents.processors.mainProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = ProcessorError
    target = ProcessorTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainProcessor(id=70)
        instance = ProcessorError(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainProcessor"
        assert instance.isConform == True
