"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerInitialized
    target = ScenarioTriggerTarget()
