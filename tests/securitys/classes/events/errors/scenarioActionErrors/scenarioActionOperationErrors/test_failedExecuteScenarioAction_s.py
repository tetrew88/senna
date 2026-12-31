"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedExecuteScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedExecuteScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedExecuteScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedExecuteScenarioAction
    target = ScenarioActionTarget()
