"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerOperationError
    target = ScenarioTriggerTarget()
