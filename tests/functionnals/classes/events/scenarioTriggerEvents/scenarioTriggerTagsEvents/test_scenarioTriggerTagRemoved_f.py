"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTagRemoved
    target = ScenarioTriggerTarget()
