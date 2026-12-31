"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionCloned
    target = ScenarioActionTarget()
