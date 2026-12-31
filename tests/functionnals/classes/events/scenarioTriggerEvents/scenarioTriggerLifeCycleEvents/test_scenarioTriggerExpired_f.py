"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerExpired
    target = ScenarioTriggerTarget()
