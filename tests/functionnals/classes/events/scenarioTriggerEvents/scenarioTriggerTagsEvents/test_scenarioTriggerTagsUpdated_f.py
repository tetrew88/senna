"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTagsUpdated
    target = ScenarioTriggerTarget()
