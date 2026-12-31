"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioAction
    target = ScenarioTarget()
