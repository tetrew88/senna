"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionLockedError
    target = ScenarioConditionTarget()
