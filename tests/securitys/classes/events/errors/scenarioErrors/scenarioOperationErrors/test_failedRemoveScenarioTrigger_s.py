"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioTrigger
    target = ScenarioTarget()
