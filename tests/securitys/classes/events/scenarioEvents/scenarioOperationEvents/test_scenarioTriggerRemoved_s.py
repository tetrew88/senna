"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerRemoved
    target = ScenarioTarget()
