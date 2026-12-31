"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.failedCheckScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioTrigger
    target = ScenarioTriggerTarget()
