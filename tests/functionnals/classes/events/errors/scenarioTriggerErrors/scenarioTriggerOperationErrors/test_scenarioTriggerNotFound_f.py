"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerNotFound
    target = ScenarioTriggerTarget()
