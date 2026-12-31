"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedExecuteScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedExecuteScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedExecuteScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedExecuteScenarioAction
    target = ScenarioActionTarget()
