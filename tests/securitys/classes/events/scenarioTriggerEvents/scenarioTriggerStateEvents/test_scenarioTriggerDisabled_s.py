"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerDisabled
    target = ScenarioTriggerTarget()
