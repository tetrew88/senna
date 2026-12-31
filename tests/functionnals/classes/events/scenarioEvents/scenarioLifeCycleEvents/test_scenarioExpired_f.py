"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioExpired
    target = ScenarioTarget()
