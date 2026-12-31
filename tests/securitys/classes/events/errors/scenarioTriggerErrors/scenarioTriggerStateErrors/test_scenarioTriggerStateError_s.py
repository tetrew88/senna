"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerStateError
    target = ScenarioTriggerTarget()
