"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerCloned
    target = ScenarioTriggerTarget()
