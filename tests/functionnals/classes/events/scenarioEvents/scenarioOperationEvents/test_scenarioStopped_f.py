"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStopped
    target = ScenarioTarget()
