"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTagAdded
    target = ScenarioActionTarget()
