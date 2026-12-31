"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerOperationError
    target = ScenarioTriggerTarget()
