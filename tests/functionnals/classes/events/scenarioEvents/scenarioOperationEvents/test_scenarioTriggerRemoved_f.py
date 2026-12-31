"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerRemoved
    target = ScenarioTarget()
