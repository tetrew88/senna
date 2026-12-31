"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioPriorityChanged
    target = ScenarioTarget()
