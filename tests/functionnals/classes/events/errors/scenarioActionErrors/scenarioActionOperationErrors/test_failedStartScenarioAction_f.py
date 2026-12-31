"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedStartScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartScenarioAction
    target = ScenarioActionTarget()
