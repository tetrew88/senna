"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerInspected
    target = ScenarioTriggerTarget()
