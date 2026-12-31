"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioExecuted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioExecuted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioExecuted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioExecuted
    target = ScenarioTarget()
