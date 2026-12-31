"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerAdded
    target = ScenarioTarget()
