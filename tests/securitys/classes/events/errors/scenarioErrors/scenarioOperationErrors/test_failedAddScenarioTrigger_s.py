"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioTrigger
    target = ScenarioTarget()
