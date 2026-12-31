"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerNotFound
    target = ScenarioTriggerTarget()
