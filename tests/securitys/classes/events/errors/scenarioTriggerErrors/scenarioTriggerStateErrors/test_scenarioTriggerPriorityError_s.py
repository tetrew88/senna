"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerPriorityError
    target = ScenarioTriggerTarget()
