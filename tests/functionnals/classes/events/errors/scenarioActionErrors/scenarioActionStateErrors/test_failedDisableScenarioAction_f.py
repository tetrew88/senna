"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedDisableScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableScenarioAction
    target = ScenarioActionTarget()
