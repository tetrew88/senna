"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioExecuted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioExecuted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioExecuted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioExecuted
    target = ScenarioTarget()
