"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerDisabled
    target = ScenarioTriggerTarget()
