"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionStateChanged
    target = ScenarioActionTarget()
