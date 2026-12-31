"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStarted
    target = ScenarioTarget()
