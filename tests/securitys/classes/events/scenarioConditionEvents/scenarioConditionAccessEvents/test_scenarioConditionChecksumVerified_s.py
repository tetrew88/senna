"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionChecksumVerified
    target = ScenarioConditionTarget()
