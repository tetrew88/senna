"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionAccessDenied
    target = ScenarioConditionTarget()
