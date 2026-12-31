"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerUpdated
    target = ScenarioTriggerTarget()
