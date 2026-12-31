"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioBlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioBlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioBlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioBlocked
    target = ScenarioTarget()
