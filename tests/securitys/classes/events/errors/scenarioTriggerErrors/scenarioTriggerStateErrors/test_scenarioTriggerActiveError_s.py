"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerActiveError
    target = ScenarioTriggerTarget()
