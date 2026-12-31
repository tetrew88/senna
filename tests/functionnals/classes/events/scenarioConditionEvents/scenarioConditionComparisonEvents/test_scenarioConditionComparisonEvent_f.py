"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionComparisonEvent
    target = ScenarioConditionTarget()
