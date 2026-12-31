"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionActivated
    target = ScenarioConditionTarget()
