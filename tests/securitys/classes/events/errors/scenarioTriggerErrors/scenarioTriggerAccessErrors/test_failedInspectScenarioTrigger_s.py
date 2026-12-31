"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedInspectScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectScenarioTrigger
    target = ScenarioTriggerTarget()
