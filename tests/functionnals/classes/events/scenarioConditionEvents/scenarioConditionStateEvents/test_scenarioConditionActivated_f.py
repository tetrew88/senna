"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionActivated
    target = ScenarioConditionTarget()
