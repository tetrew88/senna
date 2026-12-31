"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerTagsUpdated
    target = ScenarioTriggerTarget()
