"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerInactiveError
    target = ScenarioTriggerTarget()
