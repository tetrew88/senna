"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionDisabled
    target = ScenarioConditionTarget()
