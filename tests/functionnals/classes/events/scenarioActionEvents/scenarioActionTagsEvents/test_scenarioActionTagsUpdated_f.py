"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTagsUpdated
    target = ScenarioActionTarget()
