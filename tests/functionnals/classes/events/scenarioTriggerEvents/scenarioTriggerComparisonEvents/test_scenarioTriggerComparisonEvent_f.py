"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerComparisonEvent
    target = ScenarioTriggerTarget()
