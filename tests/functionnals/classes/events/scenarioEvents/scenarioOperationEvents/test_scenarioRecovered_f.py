"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioRecovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioRecovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioRecovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioRecovered
    target = ScenarioTarget()
