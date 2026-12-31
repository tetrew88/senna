"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedCheckScenarioTriggerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioTriggerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioTriggerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioTriggerConformity
    target = ScenarioTriggerTarget()
