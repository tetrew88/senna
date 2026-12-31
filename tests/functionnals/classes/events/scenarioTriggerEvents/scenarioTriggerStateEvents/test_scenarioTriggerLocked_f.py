"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerLocked
    target = ScenarioTriggerTarget()
