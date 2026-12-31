"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTagRemoved
    target = ScenarioActionTarget()
