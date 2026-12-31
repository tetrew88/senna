"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedStartScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartScenarioAction
    target = ScenarioActionTarget()
