"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerLifeCycleError
    target = ScenarioTriggerTarget()
