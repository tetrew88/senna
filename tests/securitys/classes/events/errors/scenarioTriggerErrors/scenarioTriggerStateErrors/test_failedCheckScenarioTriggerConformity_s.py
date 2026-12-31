"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedCheckScenarioTriggerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioTriggerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioTriggerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioTriggerConformity
    target = ScenarioTriggerTarget()
