"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerExpiredError
    target = ScenarioTriggerTarget()
