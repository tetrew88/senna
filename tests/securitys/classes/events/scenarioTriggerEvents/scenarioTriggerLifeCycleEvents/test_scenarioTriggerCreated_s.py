"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerCreated
    target = ScenarioTriggerTarget()
