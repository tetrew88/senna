"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerUnlockedError
    target = ScenarioTriggerTarget()
