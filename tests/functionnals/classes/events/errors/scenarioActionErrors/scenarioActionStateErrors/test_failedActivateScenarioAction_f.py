"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedActivateScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateScenarioAction
    target = ScenarioActionTarget()
