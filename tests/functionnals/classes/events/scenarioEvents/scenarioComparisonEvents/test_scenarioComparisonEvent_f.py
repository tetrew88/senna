"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioComparisonEvent
    target = ScenarioTarget()
