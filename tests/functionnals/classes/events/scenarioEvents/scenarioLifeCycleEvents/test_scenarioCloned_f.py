"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioCloned
    target = ScenarioTarget()
