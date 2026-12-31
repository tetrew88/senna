"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedActivateScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateScenarioTrigger
    target = ScenarioTriggerTarget()
