"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTagsUpdated
    target = ScenarioActionTarget()
