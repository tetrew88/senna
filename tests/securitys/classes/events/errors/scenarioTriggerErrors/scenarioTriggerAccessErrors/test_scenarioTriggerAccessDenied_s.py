"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerAccessDenied
    target = ScenarioTriggerTarget()
