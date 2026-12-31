"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionComparisonEvent
    target = ScenarioActionTarget()
