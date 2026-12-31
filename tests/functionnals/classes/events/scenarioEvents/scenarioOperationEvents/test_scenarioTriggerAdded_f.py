"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerAdded
    target = ScenarioTarget()
