"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerAccessError
    target = ScenarioTriggerTarget()
