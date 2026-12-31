"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTagsUpdated
    target = ScenarioTarget()
