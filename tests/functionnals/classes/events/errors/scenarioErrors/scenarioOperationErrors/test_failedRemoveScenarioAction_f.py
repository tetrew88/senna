"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioAction
    target = ScenarioTarget()
