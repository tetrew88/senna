"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedDisableScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableScenarioTrigger
    target = ScenarioTriggerTarget()
