"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerUnlockedError
    target = ScenarioTriggerTarget()
