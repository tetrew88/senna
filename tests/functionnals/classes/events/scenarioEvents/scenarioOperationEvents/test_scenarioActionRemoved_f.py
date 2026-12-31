"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionRemoved
    target = ScenarioTarget()
