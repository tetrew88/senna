"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTagAdded
    target = ScenarioTriggerTarget()
