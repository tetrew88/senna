"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionChecksumVerified
    target = ScenarioConditionTarget()
