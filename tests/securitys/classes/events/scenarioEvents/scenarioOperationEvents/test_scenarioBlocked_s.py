"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioBlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioBlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioBlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioBlocked
    target = ScenarioTarget()
