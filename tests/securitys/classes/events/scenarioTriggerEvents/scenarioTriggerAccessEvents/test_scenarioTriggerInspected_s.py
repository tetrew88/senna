"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerInspected
    target = ScenarioTriggerTarget()
