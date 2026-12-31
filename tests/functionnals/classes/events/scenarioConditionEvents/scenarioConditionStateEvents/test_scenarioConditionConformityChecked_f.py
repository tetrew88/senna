"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionConformityChecked
    target = ScenarioConditionTarget()
