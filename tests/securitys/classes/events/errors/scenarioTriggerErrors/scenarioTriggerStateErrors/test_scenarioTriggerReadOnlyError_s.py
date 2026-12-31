"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerReadOnlyError
    target = ScenarioTriggerTarget()
