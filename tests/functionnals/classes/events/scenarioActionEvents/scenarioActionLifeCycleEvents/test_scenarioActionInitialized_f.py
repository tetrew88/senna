"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionInitialized
    target = ScenarioActionTarget()
