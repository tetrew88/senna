"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionPriorityChanged
    target = ScenarioActionTarget()
