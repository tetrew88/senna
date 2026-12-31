"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioTriggerPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioTriggerPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioTriggerPriority
    target = ScenarioTriggerTarget()
