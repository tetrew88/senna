"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerPriorityError
    target = ScenarioTriggerTarget()
