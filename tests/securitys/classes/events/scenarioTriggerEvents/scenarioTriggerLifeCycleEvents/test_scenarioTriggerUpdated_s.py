"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerUpdated
    target = ScenarioTriggerTarget()
