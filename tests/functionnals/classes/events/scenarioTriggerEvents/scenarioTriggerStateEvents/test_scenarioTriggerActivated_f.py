"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerActivated
    target = ScenarioTriggerTarget()
