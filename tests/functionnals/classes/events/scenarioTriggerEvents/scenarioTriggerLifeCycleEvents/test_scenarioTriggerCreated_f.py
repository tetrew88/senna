"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerCreated
    target = ScenarioTriggerTarget()
