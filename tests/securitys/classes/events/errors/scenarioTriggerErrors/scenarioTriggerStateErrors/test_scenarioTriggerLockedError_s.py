"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerLockedError
    target = ScenarioTriggerTarget()
