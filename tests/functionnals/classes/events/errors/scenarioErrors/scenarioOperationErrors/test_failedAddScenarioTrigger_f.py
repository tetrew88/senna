"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioTrigger
    target = ScenarioTarget()
