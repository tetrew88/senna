"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStateChanged
    target = ScenarioTarget()
