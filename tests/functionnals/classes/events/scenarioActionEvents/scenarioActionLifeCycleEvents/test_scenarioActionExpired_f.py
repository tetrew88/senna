"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionExpired
    target = ScenarioActionTarget()
