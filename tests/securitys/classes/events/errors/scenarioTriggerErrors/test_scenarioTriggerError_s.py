"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerError
    target = ScenarioTriggerTarget()
