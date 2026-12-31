"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerChecksumVerified
    target = ScenarioTriggerTarget()
