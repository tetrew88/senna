"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerUnlocked
    target = ScenarioTriggerTarget()
