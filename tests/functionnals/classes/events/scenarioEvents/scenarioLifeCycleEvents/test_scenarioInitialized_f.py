"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioInitialized
    target = ScenarioTarget()
