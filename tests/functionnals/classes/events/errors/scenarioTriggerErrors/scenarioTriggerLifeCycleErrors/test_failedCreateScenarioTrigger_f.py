"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCreateScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateScenarioTrigger
    target = ScenarioTriggerTarget()
