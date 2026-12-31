"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedActivateScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateScenarioTrigger
    target = ScenarioTriggerTarget()
