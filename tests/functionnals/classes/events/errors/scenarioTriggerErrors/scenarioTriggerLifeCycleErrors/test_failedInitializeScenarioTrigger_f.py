"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedInitializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeScenarioTrigger
    target = ScenarioTriggerTarget()
