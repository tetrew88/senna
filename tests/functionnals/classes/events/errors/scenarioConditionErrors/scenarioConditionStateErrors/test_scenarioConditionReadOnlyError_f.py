"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionReadOnlyError
    target = ScenarioConditionTarget()
