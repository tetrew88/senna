"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioTrigger
    target = ScenarioTarget()
