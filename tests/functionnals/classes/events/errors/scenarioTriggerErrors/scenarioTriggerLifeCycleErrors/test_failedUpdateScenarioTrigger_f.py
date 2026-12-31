"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTrigger
    target = ScenarioTriggerTarget()
