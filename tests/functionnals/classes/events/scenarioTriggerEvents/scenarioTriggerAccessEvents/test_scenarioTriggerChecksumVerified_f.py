"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerChecksumVerified
    target = ScenarioTriggerTarget()
