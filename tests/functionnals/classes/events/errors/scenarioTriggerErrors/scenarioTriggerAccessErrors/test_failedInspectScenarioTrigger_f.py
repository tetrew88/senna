"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedInspectScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectScenarioTrigger
    target = ScenarioTriggerTarget()
