"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionPriorityChanged
    target = ScenarioActionTarget()
