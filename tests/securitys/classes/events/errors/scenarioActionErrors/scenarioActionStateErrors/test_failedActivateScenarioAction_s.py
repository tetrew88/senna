"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedActivateScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateScenarioAction
    target = ScenarioActionTarget()
