"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioPriorityChanged
    target = ScenarioTarget()
