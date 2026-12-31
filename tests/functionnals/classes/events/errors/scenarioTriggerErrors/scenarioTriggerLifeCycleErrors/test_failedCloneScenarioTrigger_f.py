"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCloneScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneScenarioTrigger
    target = ScenarioTriggerTarget()
